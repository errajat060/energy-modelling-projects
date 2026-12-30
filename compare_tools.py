"""Solves the same summer week with every program found on this computer and writes results/tools.csv.

Cost: the answer. Solve: only the solver, median of five runs. Total: start of the program, reading,
building the model and solving, median of five runs. Run it alone, without other heavy programs.
"""
import csv
import re
import shutil
import statistics
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUNS = 5
PYTHON = """
import time
from model import Plant, matrices, money, perfect, read_data
price, solar = read_data(); price, solar = price[3840:4008], solar[3840:4008].round(8)
perfect(Plant(), price, solar)
start = time.perf_counter(); r = perfect(Plant(), price, solar); used = time.perf_counter() - start
print(f"COST {money(Plant(), price, r).sum():.6f} SOLVE {used:.6f}")
"""


def measure(name, command, folder, read):
    solve, total, cost = [], [], None
    for _ in range(RUNS):
        start = time.perf_counter()
        done = subprocess.run(command, cwd=folder, capture_output=True, text=True)
        total.append(time.perf_counter() - start)
        if done.returncode:
            print(name, "did not run:", (done.stdout + done.stderr)[-300:])
            return None
        cost, used = read(done.stdout)
        solve.append(used)
    return [name, f"{cost:.6f}", f"{statistics.median(solve):.4f}", f"{statistics.median(total):.2f}"]


def from_text(out):
    return tuple(float(re.search(k + r" ([-\d.]+)", out)[1]) for k in ("COST", "SOLVE"))


def main():
    rows = [measure("Python, SciPy with HiGHS", [sys.executable, "-B", "-c", PYTHON], HERE, from_text)]
    gams = sys.argv[1] if len(sys.argv) > 1 else shutil.which("gams")
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        if gams:
            for f in ("one_week.gms", "week.inc"):
                shutil.copy(HERE / "gams" / f, tmp)

            def from_gams(_):
                time_used = re.search(r"RESOURCE USAGE, LIMIT\s+([\d.]+)", (tmp / "one_week.lst").read_text(errors="replace"))
                return float((tmp / "result.txt").read_text()), float(time_used[1])
            for solver in ("CPLEX", "HIGHS", "CBC", "SOPLEX"):
                rows.append(measure(f"GAMS with {solver}", [gams, "one_week.gms", f"lp={solver}", "lo=2"], tmp, from_gams))
        script = (HERE / "matlab" / "one_week.m").as_posix()
        if shutil.which("octave-cli"):
            rows.append(measure("Octave with GLPK", ["octave-cli", "--no-gui", "--eval", f"set(0,'defaultfigurevisible','off'); run('{script}')"], tmp, from_text))
        if shutil.which("matlab"):
            rows.append(measure("MATLAB with linprog", ["matlab", "-batch", f"run('{script}')"], tmp, from_text))
    rows = [r for r in rows if r]
    with open(HERE / "results" / "tools.csv", "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows([["program", "cost_eur", "solve_s", "total_s"], *rows])
    for r in rows:
        print(*r, sep=" | ")


if __name__ == "__main__":
    main()
