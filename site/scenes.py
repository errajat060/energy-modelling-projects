"""One small moving drawing for every project. Each loop takes 9 seconds and has three steps.

The drawings show the principle and are not to scale. Numbers in them are results of the projects.
"""
import math

H2, HOT, WATER, INK, MUTE, LINE, BOX = "var(--acc)", "var(--amb)", "var(--pipe)", "var(--ink)", "var(--mute)", "var(--line)", "var(--solid)"
T = 9


def an(attr, values, times="", dur=T, mode="", begin=0):
    extra = (f' keyTimes="{times}"' if times else "") + (f' begin="{begin}s"' if begin else "") + (f' calcMode="{mode}"' if mode else "")
    return f'<animate attributeName="{attr}" values="{values}"{extra} dur="{dur}s" repeatCount="indefinite"/>'


def turn(values, times="", dur=T, kind="translate"):
    extra = f' keyTimes="{times}"' if times else ""
    return f'<animateTransform attributeName="transform" type="{kind}" values="{values}"{extra} dur="{dur}s" repeatCount="indefinite"/>'


def during(inner, start, end):
    """Show something only in a part of the loop, from 0 to 1."""
    if start == 0:
        values, times = "1;0", f"0;{end}"
    elif end == 1:
        values, times = "0;1", f"0;{start}"
    else:
        values, times = "0;1;0", f"0;{start};{end}"
    return f"<g>{inner}{an('opacity', values, times, mode='discrete')}</g>"


def flow(path, color=H2, n=4, dur=3.0, r=4.5, text=""):
    """Dots that move along a path."""
    mark = f'<circle r="{r}" fill="{color}"/>' + (f'<text y="4" text-anchor="middle" font-size="9" font-weight="700" fill="var(--on)">{text}</text>' if text else "")
    return "".join(f'<g>{mark}<animateMotion path="{path}" dur="{dur}s" begin="{-dur * i / n:.2f}s" repeatCount="indefinite"/></g>' for i in range(n))


def text(x, y, words, size=12, color=INK, anchor="middle", weight=600):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{weight}" fill="{color}">{words}</text>'


def box(x, y, w, h, words="", color=MUTE):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{BOX}" stroke="{color}" stroke-width="1.6"/>' + (text(x + w / 2, y + h / 2 + 4, words) if words else "")


def pipe(path, width=9):
    return f'<path d="{path}" fill="none" stroke="{LINE}" stroke-width="{width}" stroke-linejoin="round"/>'


def tank(x, y, w, h, levels, times, color=H2):
    """A tank with a moving level. Levels are shares from 0 to 1."""
    hs = ";".join(f"{(h - 6) * v:.1f}" for v in levels)
    ys = ";".join(f"{y + 3 + (h - 6) * (1 - v):.1f}" for v in levels)
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="{BOX}"/><rect x="{x + 3}" width="{w - 6}" rx="6" fill="{color}" opacity=".75">'
            f'{an("height", hs, times)}{an("y", ys, times)}</rect><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="none" stroke="{MUTE}" stroke-width="1.6"/>')


def turbine(x, y, size=1.0, dur=4):
    blades = "".join(f'<path d="M0 0L-3 -8L0 -34L3 -8Z" transform="rotate({a})"/>' for a in (0, 120, 240))
    return (f'<g transform="translate({x} {y}) scale({size})"><path d="M-2 0L-4 78H4L2 0Z" fill="{MUTE}"/><g fill="{INK}">{blades}'
            f'{turn("0;360", dur=dur, kind="rotate")}</g><circle r="4" fill="{H2}"/></g>')


def house(x, y, glow_values, times):
    return (f'<path d="M{x} {y + 18}L{x + 20} {y}L{x + 40} {y + 18}V{y + 46}H{x}Z" fill="{BOX}" stroke="{MUTE}" stroke-width="1.6" stroke-linejoin="round"/>'
            f'<rect x="{x + 13}" y="{y + 22}" width="14" height="14" rx="2" fill="{HOT}">{an("opacity", glow_values, times)}</rect>')


def panel(x, y):
    return f'<path d="M{x} {y + 24}L{x + 10} {y}H{x + 52}L{x + 42} {y + 24}Z" fill="{WATER}" opacity=".55" stroke="{INK}" stroke-width="1.2"/><path d="M{x + 5} {y + 12}H{x + 47}M{x + 24} {y}L{x + 14} {y + 24}M{x + 38} {y}L{x + 28} {y + 24}" stroke="{INK}" stroke-width=".8"/>'


def sea(y):
    wave = f"M-40 {y}" + "q10 -7 20 0t20 0" * 10 + f"V180H-40Z"
    return f'<path d="{wave}" fill="{WATER}" opacity=".35">{turn("0 0;40 0", dur=4)}</path>'


def cell(kind):
    """A cell in side view. AEM moves OH- from the hydrogen side, PEM moves H+ from the oxygen side."""
    left, right = ("H₂", "O₂") if kind == "AEM" else ("O₂", "H₂")
    colors = {"H₂": H2, "O₂": HOT}
    ion = "OH⁻" if kind == "AEM" else "H⁺"
    out = f'<rect x="34" y="42" width="252" height="112" rx="12" fill="{WATER}" opacity=".16"/><path d="M103 42V22H217V42" fill="none" stroke="{MUTE}" stroke-width="2"/>'
    out += flow("M217 42V22H103V42" if kind == "AEM" else "M103 42V22H217V42", HOT, 4, 3, 3)
    out += f'<rect x="96" y="42" width="14" height="112" fill="{MUTE}"/><rect x="210" y="42" width="14" height="112" fill="{MUTE}"/><rect x="142" y="42" width="36" height="112" fill="{INK}" opacity=".2"/>'
    out += "".join(flow(f"M116 {y}H204", INK, 2, 3.6 + i * .5, 3.5) for i, y in enumerate((66, 98, 130)))
    out += flow("M80 146Q72 100 80 46", colors[left], 4, 2.6, 5) + flow("M58 146Q66 100 56 46", colors[left], 3, 3.1, 4)
    out += flow("M242 146Q250 100 242 46", colors[right], 4 if right == "H₂" else 3, 2.8, 5) + flow("M264 146Q256 100 266 46", colors[right], 3 if right == "H₂" else 1, 3.3, 4)
    return out + text(66, 172, left, 13, colors[left]) + text(254, 172, right, 13, colors[right]) + text(160, 172, f"{ion} crosses", 12)


def electrolyzer():
    bars = [14, 10, 18, 22, 56, 64, 60, 48, 26, 20, 16, 24]
    out = "".join(f'<rect x="{16 + 16 * i}" y="{150 - h}" width="12" height="{h}" rx="3" fill="{HOT if h > 40 else H2}" opacity=".85"/>' for i, h in enumerate(bars))
    out += f'<path d="M12 150H208" stroke="{MUTE}"/><path d="M0 0V-88" stroke="{INK}" stroke-width="2" stroke-dasharray="4 4">{turn("16 152;206 152")}</path>' + text(110, 170, "Power price over time", 12, MUTE, weight=500)
    run = flow("M196 40H232", HOT, 3, 1.2, 3.5) + flow("M265 58V92", H2, 3, 1.2)
    out += pipe("M265 58V92") + during(run, 0, .333) + during(run, .667, 1) + box(226, 22, 78, 36, "Electrolyzer", H2).replace('font-size="12"', 'font-size="11.5"')
    out += during(text(110, 24, "Cheap: run", 14, H2), 0, .333) + during(text(110, 24, "Expensive: rest", 14, HOT), .333, .667) + during(text(110, 24, "Cheap: run", 14, H2), .667, 1)
    return out + tank(242, 92, 46, 62, [.3, .85, .12, .3], "0;.333;.667;1") + flow("M288 142H318", H2, 3, 1.6) + text(265, 170, "Tank", 12, MUTE)


def aem():
    leak = flow("M116 82H236", H2, 3, 3.4, 5) + flow("M116 114H236", H2, 2, 3.9, 5)
    return (cell("AEM") + during(leak, .333, 1) + during(text(160, 14, "1.5 bar", 14), 0, .333) + during(text(160, 14, "35 bar: hydrogen slips through", 13, HOT), .333, .667)
            + during(text(160, 14, "4.71 at 1.5 bar, 6.40 EUR/kg at 35 bar", 13), .667, 1))


def pem():
    return cell("PEM") + flow("M14 120H90", WATER, 3, 2.4, 4) + text(20, 108, "Water", 12, WATER, "start")


def offshore():
    out = f'<path d="M262 180V128Q286 112 320 110V180Z" fill="{MUTE}" opacity=".55"/>' + turbine(58, 48) + sea(126)
    out += f'<path d="M124 92H232M136 92V170M220 92V170" stroke="{MUTE}" stroke-width="4"/>' + pipe("M202 92V158H262L300 122", 7) + flow("M202 92V158H262L300 122", H2, 6, 4.2)
    out += box(128, 58, 42, 34, "Water", WATER).replace('font-size="12"', 'font-size="11"') + box(182, 58, 44, 34, "H₂", H2)
    out += flow("M149 158V92", WATER, 4, 2.4, 4) + flow("M170 75H182", WATER, 1, 1, 3.5) + f'<path d="M64 48Q140 14 204 58" fill="none" stroke="{MUTE}" stroke-width="1.4"/>' + flow("M64 48Q140 14 204 58", HOT, 4, 2.4, 3.5)
    return out + text(298, 104, "Shore", 12, MUTE) + text(176, 16, "Power", 12, HOT)


def pipeline():
    factory = f'<path d="M262 128V66L276 76V66L290 76V46H304V128Z" fill="{BOX}" stroke="{MUTE}" stroke-width="1.6" stroke-linejoin="round"/>'
    out = turbine(28, 38, .55, 3) + flow("M34 52H60", HOT, 3, 1.4, 3) + box(60, 36, 36, 32, "H₂", H2) + pipe("M96 52H232V84H262") + flow("M96 52H232V84H262", H2, 8, 4.4) + text(164, 40, "Pipeline 5.49 EUR/kg", 12.5)
    out += panel(66, 116) + flow("M112 128H142", HOT, 3, 1.4, 3) + box(142, 112, 36, 32, "H₂", H2) + pipe("M178 128H196M230 128H262V116") + flow("M178 128H262V116", H2, 4, 3) + tank(196, 108, 34, 40, [.7, .15, .7], "0;.6;1")
    return out + factory + text(164, 168, "Made on site 9.40 EUR/kg", 12.5, HOT) + text(283, 146, "User", 12, MUTE)


def iron():
    out = f'<path d="M124 20H196L206 128L180 154H140L114 128Z" fill="{BOX}" stroke="{MUTE}" stroke-width="2" stroke-linejoin="round"/>'
    for i, x in enumerate((138, 152, 166, 180)):
        for j in range(3):
            begin = -(i * 1.1 + j * 3)
            out += (f'<circle r="6" fill="#b4532a"><animate attributeName="fill" values="#b4532a;#b4532a;#94a3b8;#94a3b8" keyTimes="0;.3;.75;1" dur="{T}s" begin="{begin:.1f}s" repeatCount="indefinite"/>'
                    f'<animateMotion path="M{x} 22L{160 + (x - 160) * 1.15:.0f} 118L{160 + (x - 160) * .4:.0f} 156" dur="{T}s" begin="{begin:.1f}s" repeatCount="indefinite"/></circle>')
    out += pipe("M20 118H116") + flow("M20 118H112L134 96V40", H2, 6, 3.6) + flow("M20 118H112L186 84V40", H2, 5, 4.2, 4) + pipe("M198 40H300") + flow("M190 40H300", WATER, 5, 3, 4.5)
    return out + text(56, 106, "Hydrogen", 12.5, H2) + text(252, 28, "Steam", 12.5, WATER) + text(92, 30, "Iron ore", 12.5) + text(222, 162, "Iron", 12.5, MUTE)


def trains():
    train = f'<path d="M0 0H104Q124 0 128 24V32H0Z" fill="{BOX}" stroke="{H2}" stroke-width="2"/><g fill="{H2}" opacity=".7"><rect x="10" y="7" width="18" height="11" rx="2"/><rect x="36" y="7" width="18" height="11" rx="2"/><rect x="62" y="7" width="18" height="11" rx="2"/></g><g fill="{MUTE}"><circle cx="22" cy="34" r="5"/><circle cx="46" cy="34" r="5"/><circle cx="84" cy="34" r="5"/><circle cx="108" cy="34" r="5"/></g>'
    bus = train.replace("M0 0H104Q124 0 128 24V32H0Z", "M4 -6H78Q84 -6 84 0V32H4Z").replace(H2, HOT).replace('<circle cx="46" cy="34" r="5"/>', "").replace('<circle cx="108" cy="34" r="5"/>', "").replace('cx="84"', 'cx="68"').replace('<rect x="62" y="7" width="18"', '<rect x="60" y="7" width="16"')
    out = f'<path d="M0 162H320" stroke="{MUTE}" stroke-width="3"/>' + box(20, 20, 84, 38, "Electrolyzer", H2) + pipe("M104 39H146") + flow("M104 39H146", H2, 3, 1.8) + tank(146, 14, 44, 62, [.8, .8, .25, .55, .2, .8], "0;.15;.42;.66;.88;1")
    out += f'<path d="M190 62H226V116" fill="none" stroke="{MUTE}" stroke-width="4"/>' + during(flow("M190 62H226V116", H2, 5, 1.8), .15, .42) + during(flow("M190 62H226V116", H2, 5, 1.8), .68, .88)
    out += f'<g>{train}{turn("-140 122;110 122;110 122;340 122;340 122", "0;.14;.43;.56;1")}</g><g>{bus}{turn("-100 124;-100 124;152 124;152 124;340 124", "0;.54;.67;.89;1")}</g>'
    return out + text(168, 92, "Tank", 12, MUTE) + text(268, 34, "One day", 12, MUTE) + text(268, 50, "349 kg", 14)


def waste_heat():
    heat = "M92 118q8 -8 16 0t16 0"
    out = box(8, 96, 84, 44, "Electrolyzer", H2) + flow("M50 96V20", H2, 4, 2.6) + text(74, 36, "H₂", 13, H2) + pipe(heat, 12) + flow(heat, HOT, 3, 1.5) + box(124, 96, 72, 44, "Heat pump", HOT)
    out += f'<path d="M160 60V96" stroke="{MUTE}" stroke-width="2"/>' + flow("M160 60V96", HOT, 2, 1.4, 3) + text(160, 52, "Power", 12, MUTE)
    out += pipe("M196 118H316", 12) + flow("M196 118H316", HOT, 6, 2.6, 5) + house(214, 58, ".15;.9;1;.15", "0;.4;.9;1") + house(264, 58, ".15;.15;1;.15", "0;.3;.9;1")
    return out + text(62, 160, "warm", 12, MUTE) + text(256, 144, "hot water", 12, MUTE) + during(text(250, 34, "Cost 21 % lower", 14, HOT), .667, 1)


def hydride():
    atoms = "".join(f'<circle cx="{112 + 24 * i}" cy="{66 + 24 * j}" r="8" fill="{MUTE}" opacity=".8"/>' for i in range(5) for j in range(3))
    inside = "".join(f'<circle cx="{124 + 24 * i}" cy="{78 + 24 * j}" r="4" fill="{H2}"><animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;{.03 + .035 * (i + j * 2):.2f};{.08 + .035 * (i + j * 2):.2f};{.6 + .04 * (3 - i):.2f};{.7 + .04 * (3 - i):.2f};1" dur="{T}s" repeatCount="indefinite"/></circle>' for i in range(4) for j in range(2))
    out = f'<rect x="92" y="44" width="136" height="90" rx="22" fill="{WATER}" opacity=".3">{an("opacity", ".35;.35;0;0;.35", "0;.3;.45;.95;1")}</rect><rect x="92" y="44" width="136" height="90" rx="22" fill="{HOT}" opacity="0">{an("opacity", "0;0;.45;.45;0", "0;.3;.5;.92;1")}</rect>'
    out += f'<rect x="92" y="44" width="136" height="90" rx="22" fill="none" stroke="{MUTE}" stroke-width="2"/>' + pipe("M6 90H92M228 90H314") + atoms + inside + during(flow("M6 90H112", H2, 5, 2.2), 0, .333) + during(flow("M212 90H314", H2, 8, 1.4, 5.5), .667, 1)
    out += text(44, 74, "10 bar", 14, H2) + during(text(272, 74, "122 bar", 15, HOT), .667, 1)
    return out + during(text(160, 30, "Cold: metal takes hydrogen in", 13, WATER), 0, .333) + during(text(160, 30, "Heat it to 100 °C", 13, HOT), .333, .667) + during(text(160, 30, "Hydrogen leaves at high pressure", 13, HOT), .667, 1) + text(160, 158, "Metal powder", 12, MUTE)


def alkaline(points):
    """points: load in %, kWh per kg with the heater"""
    lo, hi = min(v for _, v in points), max(v for _, v in points)
    xy = [(40 + 260 * (a - points[0][0]) / (points[-1][0] - points[0][0]), 134 - 84 * (v - lo) / (hi - lo)) for a, v in points]
    path = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in reversed(xy))
    back = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in xy)
    best = min(range(len(points)), key=lambda i: points[i][1])
    bx, by = xy[best]
    steps = [math.dist(a, b) for a, b in zip(xy, xy[1:])]
    share = sum(steps[best:]) / sum(steps)  # how far the best point is along the curve, from the right
    out = f'<path d="M34 24V146H306" fill="none" stroke="{MUTE}"/><path d="{back}" fill="none" stroke="{H2}" stroke-width="3.5" stroke-linejoin="round"/><path d="M{bx:.0f} {by + 12:.0f}V146" stroke="{MUTE}" stroke-dasharray="3 4"/>'
    out += f'<circle r="8" fill="{HOT}" stroke="{INK}" stroke-width="2"><animateMotion path="{path}" dur="{T}s" keyPoints="0;{share:.3f};{share:.3f};1;1;{share:.3f};{share:.3f};0" keyTimes="0;.25;.333;.55;.64;.78;.95;1" calcMode="linear" repeatCount="indefinite"/></circle>'
    out += text(170, 168, "Load of the plant", 12, MUTE) + text(38, 18, "Electricity per kg", 12, MUTE, "start")
    return out + during(text(180, 40, "Less load saves power", 13, H2), 0, .333) + during(text(180, 40, "Too little load: heater on", 13, HOT), .333, .667) + during(text(180, 40, "Best at 53 % load", 14), .667, 1)


def vessel():
    out = sea(142) + f'<path d="M20 118H250L228 158H44Z" fill="{BOX}" stroke="{MUTE}" stroke-width="2" stroke-linejoin="round"/>'
    out += f'<rect x="54" y="56" width="150" height="56" rx="28" fill="{BOX}"/><rect x="54" y="56" width="150" height="56" rx="28" fill="{HOT}">{an("opacity", "0;.65;.65;0", "0;.72;.95;1")}</rect><rect x="54" y="56" width="150" height="56" rx="28" fill="none" stroke="{MUTE}" stroke-width="2.4"/>'
    for i in range(16):
        x, y, t = 74 + (i * 37) % 112, 68 + (i * 13) % 33, .04 * i + .03
        out += f'<circle cx="{x}" cy="{y}" r="4" fill="{H2}">{an("opacity", "0;0;1;1;0", f"0;{t:.2f};{t + .02:.2f};.95;1")}{an("cx", f"{x - 4};{x + 5};{x - 4}", dur=round(1.1 - i * .03, 2))}</circle>'
    out += pipe("M129 6V56") + during(flow("M129 6V60", H2, 4, 1), 0, .7)
    out += f'<rect x="272" y="30" width="16" height="104" rx="8" fill="{BOX}" stroke="{MUTE}" stroke-width="1.6"/><rect x="275" width="10" rx="5" fill="{HOT}">{an("height", "16;96;96;16", "0;.72;.95;1")}{an("y", "115;35;35;115", "0;.72;.95;1")}</rect>'
    return out + during(text(280, 20, "300 K", 13), 0, .333) + during(text(280, 20, "getting hot", 12, HOT), .333, .72) + during(text(280, 20, "385 K", 14, HOT), .72, 1) + text(60, 34, "20 to 350 bar", 13)


def risk():
    ends = (28, 54, 80, 106, 132)
    out = "".join(f'<path d="M18 80C60 80 80 {y} 128 {y}" fill="none" stroke="{MUTE}" stroke-width="2"/>' + flow(f"M18 80C60 80 80 {y} 128 {y}", HOT if i == 0 else H2, 1, 2.6 + i * .3, 5) for i, y in enumerate(ends)) + f'<circle cx="18" cy="80" r="7" fill="{INK}"/>'
    out += text(72, 164, "Five demands", 12, MUTE) + f'<path d="M160 144H312" stroke="{MUTE}"/>'
    for x, v, color, start in ((170, 401.7, MUTE, .3), (196, 414.7, H2, .36), (246, 540.9, MUTE, .62), (272, 521.0, H2, .68)):
        h = v * .19
        out += f'<rect x="{x}" width="22" rx="3" fill="{color}">{an("height", f"0;0;{h:.1f};{h:.1f};0", f"0;{start};{start + .08:.2f};.97;1")}{an("y", f"144;144;{144 - h:.1f};{144 - h:.1f};144", f"0;{start};{start + .08:.2f};.97;1")}</rect>'
    return out + text(194, 164, "Average", 12) + text(270, 164, "Worst case", 12) + during(text(194, 54, "+3.2 %", 14, H2), .44, 1) + during(text(270, 28, "−3.7 %", 14, H2), .76, 1)


def carbon():
    out, times = f'<path d="M14 150H306" stroke="{MUTE}"/>', "0;.3;.55;.96;1"
    for x, name, a, b, color in ((26, "Lignite", 1335, 0, HOT), (100, "Gas", 605, 625, MUTE), (174, "Nuclear", 380, 1090, WATER), (248, "Wind", 1218, 3447, H2)):
        p, q = a / 31, b / 31
        out += f'<rect x="{x}" width="46" rx="4" fill="{color}" opacity=".85">{an("height", f"{p:.1f};{p:.1f};{q:.1f};{q:.1f};{p:.1f}", times)}{an("y", f"{150 - p:.1f};{150 - p:.1f};{150 - q:.1f};{150 - q:.1f};{150 - p:.1f}", times)}</rect>' + text(x + 23, 168, name, 12)
    smoke = "".join(f'<circle r="{7 + i}" fill="{MUTE}" opacity=".6"><animateMotion path="M49 104q-14 -20 4 -36t0 -36" dur="3s" begin="{-i * .75}s" repeatCount="indefinite"/>{an("opacity", "0;.6;0", dur=3, begin=-i * .75)}</circle>' for i in range(4))
    return out + during(smoke, 0, .5) + during(text(160, 22, "CO₂ price 0 EUR/t", 14), 0, .333) + during(text(160, 22, "CO₂ price rises", 14, HOT), .333, .56) + during(text(160, 22, "80 EUR/t: CO₂ falls by 96 %", 14, H2), .56, 1)


def island():
    night = f'<rect width="320" height="180" fill="#020617" opacity="0">{an("opacity", "0;0;.55;.55;0", "0;.6;.7;.94;1")}</rect>'
    sun = f'<g><circle r="13" fill="{HOT}"/><circle r="20" fill="{HOT}" opacity=".25"/><animateMotion path="M-20 100Q150 -60 340 100" dur="{T}s" keyPoints="0.05;1;1" keyTimes="0;.66;1" calcMode="linear" repeatCount="indefinite"/></g>'
    out = night + sun + f'<path d="M0 164H320" stroke="{MUTE}" stroke-width="2"/>' + panel(14, 126) + pipe("M66 138H88M160 118H176M210 118H226", 6)
    out += during(flow("M62 146V156H290V146", HOT, 6, 2.6, 3.5), 0, .64) + during(flow("M62 130H88", HOT, 3, 1, 3.5) + flow("M142 118H176", H2, 3, 1.2), .1, .64) + during(flow("M210 118H218", H2, 2, .9) + flow("M271 118H279", HOT, 2, .9, 3.5), .68, 1)
    out += box(82, 102, 78, 32, "Electrolyzer", H2).replace('font-size="12"', 'font-size="11.5"') + tank(176, 88, 34, 56, [.1, .1, .9, .9, .1], "0;.1;.62;.68;1") + box(217, 102, 54, 32, "Fuel cell", HOT).replace('font-size="12"', 'font-size="11"') + house(277, 98, ".6;.6;1;1;.6", "0;.6;.7;.94;1")
    return out + text(193, 80, "H₂ tank", 12) + during(text(160, 24, "Day: sun fills the tank", 14, HOT), 0, .667).replace('y="24"', 'y="62"') + during(text(160, 62, "Night: the tank gives power", 14), .667, 1)


# load in % and electricity in kWh/kg with the heater, from results/python_balance.csv of the alkaline project
LOAD_CURVE = [(30, 61.1), (40, 56.4), (50, 53.8), (53, 53.2), (60, 54.0), (70, 55.2), (80, 56.5), (90, 57.7), (100, 58.9)]


def scenes():
    return {
        "electrolyzer-day-ahead-market-2025": (electrolyzer(), ["Power is cheap. The electrolyzer runs and fills the tank.", "Power gets expensive. The electrolyzer rests and the tank still delivers.", "Power is cheap again. Over 2025 this lowers the cost from 6.24 to 5.84 EUR/kg."]),
        "high-pressure-aem-stack-design": (aem(), ["At low pressure hydrogen stays on its side of the membrane.", "At 35 bar some hydrogen slips through to the oxygen. At low load that becomes a safety limit.", "So pressure in the stack does not make hydrogen cheaper in this model."]),
        "pem-electrolyzer-model": (pem(), ["Water flows in on the left, where oxygen forms.", "Protons cross the membrane. Electrons take the wire.", "They meet on the right and form hydrogen: 1.04 g/s at full load."]),
        "offshore-wind-hydrogen-water": (offshore(), ["Wind gives power at sea.", "A small unit turns seawater into pure water. It needs about 0.1 % of the electrolyzer's power.", "Power and water become hydrogen, 320 kg in four example hours."]),
        "hydrogen-pipeline-vs-onsite-germany": (pipeline(), ["Route one: make hydrogen in the north-east and send it by pipeline.", "Route two: make it next to the user. That needs a lot of storage.", "With wind and solar power only: 5.49 by pipeline, 9.40 EUR/kg on site."]),
        "hydrogen-dri-steel-balance": (iron(), ["Iron ore falls from the top. Hydrogen rises from below.", "Hydrogen takes the oxygen out of the ore. The result is steam instead of CO₂.", "1000 kg of ore give 598 kg of iron."]),
        "italy-h2-valley-rail-refueling-opt": (trains(), ["The electrolyzer fills the tank all day.", "A train arrives and the tank empties quickly. The peak hour needs 35 kg, the plant makes 30.", "Then a bus comes. Without a tank this day would not work. The data are invented."]),
        "electrolyzer-waste-heat-district-energy": (waste_heat(), ["An electrolyzer makes hydrogen and gets warm.", "A heat pump lifts this heat to a useful temperature.", "Homes use it. In the example the operating cost falls by 21 %."]),
        "metal-hydride-compressor-screening": (hydride(), ["Cold metal powder takes hydrogen in at 10 bar.", "Heat of 100 °C drives the hydrogen out again.", "It leaves at up to 122 bar on paper, without a piston. The project uses two such stages."]),
        "alkaline-electrolysis-plant-balance": (alkaline(LOAD_CURVE), ["From full load downwards the plant needs less electricity per kg.", "At very low load the stack cools down and needs a heater.", "The best point is 53 % load, with 53.2 kWh/kg."]),
        "compressed-hydrogen-bunkering": (vessel(), ["Hydrogen flows into the vessel.", "The gas inside is pressed together and warms up.", "At 350 bar it has 385 K, or 396 K with real gas properties."]),
        "risk-averse-investment-planner-gams": (risk(), ["Nobody knows which of five demands will come.", "A careful planner pays 3.2 % more on average (blue) than a neutral one (grey).", "In return the worst case costs 3.7 % less."]),
        "co2-price-investment-gams": (carbon(), ["Without a CO₂ price the model builds lignite plants.", "The CO₂ price rises to 80 EUR/t.", "Lignite disappears, wind grows and emissions fall by 96 %. The data are an own example."]),
        "solar-hydrogen-microgrid-sizing": (island(), ["The sun powers the house.", "Around noon there is too much power, so the electrolyzer fills the tank.", "At night a fuel cell turns the hydrogen back into power. Only 36 % of the electricity returns."]),
    }
