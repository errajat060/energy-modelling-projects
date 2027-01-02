"""python3 up.py <name>: fills the new GitHub repository from the prepared copy. Links to repositories that are not online yet are left out."""
import re, subprocess, sys, json
from pathlib import Path
H=Path('/home/user'); n=sys.argv[1]; LIVE=set((H/'live.txt').read_text().split())|{n}
src=next(p for p in (H/'new'/n,H/'new2'/n,H/'new3'/n,H/'new4'/n) if p.exists()); dst=H/n
run=lambda *a,**k: subprocess.run(a,check=True,capture_output=True,text=True,**k).stdout
old=run('git','ls-files',cwd=dst).split()
assert set(old)<={'README.md'},old
tar=subprocess.run(['git','archive','HEAD'],cwd=src,check=True,capture_output=True).stdout
subprocess.run(['tar','x','-C',str(dst)],input=tar,check=True)
p=dst/'README.md'; out=[]; cut=[]
for l in p.read_text().split('\n'):
    m=re.match(r'- \[.*\]\(https://github\.com/errajat060/([\w.-]+)\)$',l)
    if m and m[1] not in LIVE: cut.append(m[1]); continue
    out.append(l)
p.write_text('\n'.join(out))
run('git','add','-A',cwd=dst)
msg="Add the model, its data, checks, tests and results\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01Fz5E5G254QQMReaGbnpqXW"
run('git','commit','-q','-m',msg,cwd=dst); b=run('git','branch','--show-current',cwd=dst).strip()
subprocess.run(['git','push','-q','-u','origin',b],cwd=dst,check=True)
(H/'live.txt').write_text('\n'.join(sorted(LIVE))+'\n')
print(n,b,run('git','rev-parse','HEAD',cwd=dst).strip(),'left out:',cut)
