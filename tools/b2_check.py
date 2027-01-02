import re
from pathlib import Path
exec(Path('/home/user/new_mk.py').read_text().split("REPO={}")[0])
N=Path('/home/user/new2')
C={}
CP='''    try:
        from CoolProp.CoolProp import PropsSI
'''
CE='''    except ImportError:
        skip("CoolProp", "not installed")
'''
C['italy-hydrogen-pipeline-compressors']=dict(kind='nlp',solvers=('CONOPT','IPOPT'),data='''def gams_data():
    return ""   # this model needs no series


GAMS_JOBS = [((f"--mt={q}",), [(f"EUR/kg for {q} million t per year", RES["flows"][str(q)]["total"], 1e-6)]) for q in (1, 2, 3, 4)]
OTHER = [(f"EUR/kg for {q} million t per year", RES["flows"][str(q)]["total"], 1e-6) for q in (1, 2, 3, 4)] + [("bar at the end of the best distance for 4 million t", RES["flows"]["4"]["p2_bar"], 1e-6)]''',more=CP+'''        add("CoolProp", "density of hydrogen at 80 bar and 15 C in kg/m3", PropsSI("D", "P", m.P1, "T", m.T, "Hydrogen"), float(m.density(m.P1)), 0.005)
        flow, p2 = 4e9 / (8760 * 3600), RES["flows"]["4"]["p2_bar"] * 1e5
        low, entropy = (PropsSI(x, "P", p2, "T", m.T, "Hydrogen") for x in "HS")
        add("CoolProp", "MW of one compressor station, from the enthalpy", flow * (PropsSI("H", "P", m.P1, "S", entropy, "Hydrogen") - low) / m.ETA / 1e6, float(m.compressor(flow, p2)), 0.02)
'''+CE)
C['electrolyzers-power-grid-congestion']=dict(kind='lp',solvers=('CPLEX','HIGHS'),data=s('series("made", made[i:i + 336]) + series("need", need[i:i + 336])').replace('def gams_data():\n','def gams_data():\n    _, made, need = m.stuck(2.0)\n    i = RES["two_weeks"]["first_hour"]\n')+'''


GAMS_JOBS = [((f"--south={k}",), [(f"MWh lost in two weeks, electrolyzers in the {name}", RES["two_weeks"][name], 1e-7)]) for k, name in ((1, "south"), (0, "north"))]
OTHER = [(f"full hours per year with {g} times the plants", RES["growth"][g]["full_hours"], 1e-7) for g in ("2.0", "3.0", "4.0")] + [("TWh stuck per year with 2 times the plants", RES["growth"]["2.0"]["stuck_twh"], 1e-7),
         ("the same with the planned link", RES["with_link_twh"]["2.0"], 1e-7), ("growth of the plants for 2,000 full hours", RES["growth_for_2000"], 1e-7)]''',more='')
C['backup-plant-wind-solar-battery']=dict(kind='lp',solvers=('CPLEX','HIGHS'),data=s('series("supply", m.made(1.0)[i:i + 336])').replace('def gams_data():\n','def gams_data():\n    i = RES["two_weeks"]["first_hour"]\n')+'''


GAMS_JOBS = [((), [("MW of backup in the two hardest weeks", RES["two_weeks"]["mw"], 1e-7)])]
OTHER = [(f"MWh from the backup plant, {t} times the energy", RES["times"][t]["mwh"], 1e-8) for t in ("1.0", "1.5", "2.0")] + [("MWh from the backup plant without a battery", RES["battery"]["0"]["mwh"], 1e-8),
         ("MW of backup in the two hardest weeks", RES["two_weeks"]["mw"], 1e-7)]''',more='')
C['hydrogen-pipeline-waiting-cost']=dict(kind='lp',solvers=('CPLEX','HIGHS'),data='''def gams_data():
    return f"Scalar meanPrice / {float(m.PRICE.mean())!r} /;\\n"


GAMS_JOBS = [((f"--wait={y}",), [(f"million EUR for the best plan, pipeline after {y} years", min(m.cost(y, False), m.cost(y, True)), 1e-7)]) for y in (2, 4, 8)]
OTHER = [(f"years of waiting, {r} EUR/kg by road", RES["break_even"][str(r)], 1e-7) for r in (7, 8, 9, 11)] + [("million EUR by road, pipeline in 2034", RES["road_2034"], 1e-8), ("million EUR with an own plant, pipeline in 2034", RES["own_2034"], 1e-8)]''',more='')
C['hydrogen-truck-station-queue']=dict(kind='lp',solvers=('CPLEX','HIGHS'),data='''def gams_data():
    return "Parameter part(h) /\\n" + "\\n".join(f"  h{k + 1} {float(x)!r}" for k, x in enumerate(m.SHAPE)) + "\\n/;\\n"


GAMS_JOBS = [((f"--c={c}",), [("kg of hydrogen in the store", RES["store_kg"], 1e-7), (f"minutes in the queue, {c} dispensers", RES["dispensers"][str(c)]["minutes"], 1e-6)]) for c in (3, 4, 5)]
OTHER = [(f"minutes in the queue, {c} dispensers", RES["dispensers"][str(c)]["minutes"], 1e-7) for c in (3, 4, 5)] + [("minutes in the queue, two stations with 2 dispensers", RES["two_stations"]["minutes"], 1e-7), ("kg of hydrogen in the store", RES["store_kg"], 1e-8)]''',
more='''    for c in (3, 4):
        add("Python, simulation", f"minutes in the queue, {c} dispensers, 400,000 trucks", m.simulate(RES["rush"], c), RES["dispensers"][str(c)]["minutes"], 0.05)
''')
C['metal-hydride-tank-heat-transfer']=dict(kind='none',solvers=(),data='''NAMES = (("plain bed, water", 10), ("with graphite, water", 20), ("plain bed, air", 10))
OTHER = [(f"s to {do}, {mm} mm, {name}", RES["tank"][name][str(mm)][do]["seconds"], 0.01) for name, mm in NAMES for do in ("fill", "empty")]''',
more='''    for do in ("fill", "empty"):
        new, _, y = m.bed(do == "fill", 10, n=80)
        add("Python, finer grid", f"s to {do}, 10 mm, plain bed, water, 80 cells", new["seconds"], RES["tank"]["plain bed, water"]["10"][do]["seconds"], 0.01)
        warmer, more = y[:80].mean() - m.ROOM, y[80:160].mean() - (do == "empty")
        add("Python, energy balance", f"J/m2 through the wall to {do} 10 mm", float(m.RHO * 0.01 * (m.CP * warmer - m.W * m.DH / m.M * more)), new["heat_j_m2"], 1e-4)
''')
for n,d in C.items():
    t=CHECK.replace('@DATA@',d['data']).replace('@KIND@',d['kind']).replace('@SOLVERS@',repr(d['solvers']).replace("'",'"')).replace('@MORE@',d['more'])
    if d['kind']=='none':
        t=re.sub(r'def gams\(solver.*?\n\n\n(?=def main)','',t,flags=re.S); t=re.sub(r'    for solver in \(\):\n.*?(?=    if OCTAVE:)','',t,flags=re.S)
        t=t.replace('GAMS = os.environ.get("GAMS") or shutil.which("gams")\n','').replace('import os\n','').replace('import tempfile\n','')
        assert 'gams' not in t.lower()
    if 'Python, ' in t: t=t.replace('{r["program"]:13}','{r["program"]:23}')
    (N/n/'check.py').write_text(t)
G={}
G['italy-hydrogen-pipeline-compressors']='''$title At which pressure should the next compressor station stand? (nonlinear program)
* 1,900 km of pipeline, 80 bar after each station. The integral of the density over the pressure is used in closed form.
$if not set out $set out out.txt
$if not set mt $set mt 4
Scalar L "m" /1900e3/, D "m" /1.18/, k "m" /0.05e-3/, T "K" /288.15/, M "kg per mol" /2.016e-3/, B "m3 per mol" /14.5e-6/, mu "Pa s" /8.75e-6/, R /8.314462618/, g /1.41/, p1 "bar" /80/, eta /0.76/
       q "kg per s", A, Re, f "friction" /0.01/, ann, c;
q = %mt%*1e9/(8760*3600); A = pi*D*D/4; Re = 4*q/(pi*D*mu); ann = 0.06/(1 - 1.06**(-40)) + 0.01; c = 4*B*1e5/(R*T);
Set i /1*60/; loop(i, f = 1/sqr(2*log10(k/(3.71*D) + 2.51/(Re*sqrt(f)))));
$macro FI(x) (M/(2*B)*(2/(3*c)*(1 + c*(x))**1.5 - (x))*1e5)
$macro ZI(x) ((1 + sqrt(1 + c*(x)))/2)
Variable p "bar before the next station", n "stations", mw, cost; Equations stations, power, total;
stations.. n*(FI(p1) - FI(p))*2*D/(f*sqr(q/A)) =e= L;
power..    mw =e= n*q/M*g/(g - 1)*(ZI(p) + ZI(p1))/2*R*T*((p1/p)**((g - 1)/g) - 1)/eta/1e6;
total..    cost =e= (ann*(L/1000*(0.7*0.6 + 0.3*3.4) + 3.4*mw + 15*n)*1e6 + 100*mw*8760)/(q*3600*8760);
p.lo = 20; p.up = 79; p.l = 65; n.lo = 0.01; n.l = 10; mw.lo = 0; mw.l = 100;
Model pipe /all/; Solve pipe using nlp minimizing cost; abort$(pipe.modelStat > 2) "no optimal solution";
File o /"%out%"/; put o; put cost.l:0:12 /; putclose;
'''
G['electrolyzers-power-grid-congestion']='''$title 500 MW of electrolyzers south or north of a full line: two weeks (linear program)
* data.gms is written by check.py and holds made and need. Weather: ERA5, Open-Meteo.com, CC BY 4.0. Plants and demand: Terna.
$if not set out $set out out.txt
$if not set south $set south 1
Set t "hours" /t001*t336/;
$include data.gms
Positive Variables flow(t) "over the line", lost(t), southern(t) "power for electrolyzers", northern(t); Free Variable z;
Equations goal, south(t), north(t);
goal..     z =e= sum(t, lost(t));
south(t).. made(t) =l= need(t) + flow(t) + southern(t) + lost(t);
north(t).. northern(t) =l= flow(t);
flow.up(t) = 4000; southern.up(t) = 500*%south%; northern.up(t) = 500*(1 - %south%);
Model grid /all/; Solve grid using lp minimizing z; abort$(grid.modelStat <> 1) "no optimal solution";
File f /"%out%"/; put f; put z.l:0:6 /; putclose;
'''
G['backup-plant-wind-solar-battery']='''$title Smallest backup plant for a steady need of 100 MW: the two weeks with the least wind and sun (linear program)
* data.gms is written by check.py and holds supply, the power from wind and sun. Weather: ERA5, Open-Meteo.com, CC BY 4.0.
$if not set out $set out out.txt
Set t "hours" /t001*t336/;
$include data.gms
Positive Variables into(t), taken(t), level(t), backup; Free Variable z;
Equations goal, serve(t), battery(t);
goal..       z =e= backup;
serve(t)..   supply(t) + backup + taken(t) - into(t) =g= 100;
battery(t).. level(t) =e= level(t--1) + 0.9*into(t) - taken(t);
into.up(t) = 100; taken.up(t) = 100; level.up(t) = 400;
Model plant /all/; Solve plant using lp minimizing z; abort$(plant.modelStat <> 1) "no optimal solution";
File f /"%out%"/; put f; put z.l:0:9 /; putclose;
'''
G['hydrogen-pipeline-waiting-cost']='''$title Hydrogen by road or from an own plant until the pipeline comes (linear program)
* data.gms is written by check.py and holds meanPrice, the mean power price of 2025. Prices: Bundesnetzagentur, SMARD.de, CC BY 4.0.
* own is the share of the hydrogen that an own plant makes, so the model could also choose a mix.
$if not set out $set out out.txt
$if not set wait $set wait 8
Set y "years" /y1*y20/;
$include data.gms
Scalar rate, build, run; rate = log(1.07); build = 54/8760*2000; run = 54*meanPrice/1000 + 0.03*build;
Parameter worth(y) "EUR today for 1 EUR per year, paid during this year"; worth(y) = (exp(-rate*(ord(y) - 1)) - exp(-rate*ord(y)))/rate;
Positive Variables own, made(y), bought(y); Free Variable z;
Equations goal, use(y), size(y);
goal..    z =e= build*own + sum(y, worth(y)*(run*made(y) + (9$(ord(y) <= %wait%) + 5$(ord(y) > %wait%))*bought(y)));
use(y)..  made(y) + bought(y) =e= 1;
size(y).. made(y) =l= own;
Model plan /all/; Solve plan using lp minimizing z; abort$(plan.modelStat <> 1) "no optimal solution";
File f /"%out%"/; put f; put z.l:0:9 /; putclose;
'''
G['hydrogen-truck-station-queue']='''$title Store of a hydrogen station and the queue of trucks as a chain of states (linear programs)
* data.gms is written by check.py and holds part, the share of the trucks in every hour.
$if not set out $set out out.txt
$if not set c $set c 4
Set h "hours" /h1*h24/;
$include data.gms
Positive Variables stock(h), size; Free Variable kg; Equations goalStore, day(h), full(h);
goalStore.. kg =e= size;
day(h)..    stock(h) =e= stock(h--1) + 2000/24 - 2000*part(h);
full(h)..   stock(h) =l= size;
Model store /goalStore, day, full/; Solve store using lp minimizing kg; abort$(store.modelStat <> 1) "no optimal solution";
* 6 trucks per hour come, each dispenser fills 3 per hour. More than 80 trucks at the station practically never happen.
Set n "trucks at the station" /n0*n80/; Positive Variable chance(n); Free Variable queue; Equations goalQueue, flow(n), one;
goalQueue..                     queue =e= sum(n, max(ord(n) - 1 - %c%, 0)*chance(n))/6*60;
flow(n)$(ord(n) < card(n))..    6*chance(n) =e= 3*min(ord(n), %c%)*chance(n+1);
one..                           sum(n, chance(n)) =e= 1;
Model line /goalQueue, flow, one/; Solve line using lp minimizing queue; abort$(line.modelStat <> 1) "the queue has no solution";
File f /"%out%"/; put f; put kg.l:0:8 / queue.l:0:9 /; putclose;
'''
for n,t in G.items(): (N/n/'gams/model.gms').write_text(t)
RD='''here = fileparts(fileparts(mfilename('fullpath')));
'''
W=RD+'''id = fopen(fullfile(here, 'data', 'weather_2025.csv')); c = textscan(id, '%s %f %f %f', 'Delimiter', ',', 'HeaderLines', 1); fclose(id); air = c{2}; temp = c{3}; sun = c{4};
assert(numel(air) == 8760 && numel(sun) == 8760)
'''
O={}
O['italy-hydrogen-pipeline-compressors']='''% Second calculation. The distance between the stations comes from an integral, the best pressure from fminbnd, and ode45 follows the gas along the pipe.
D = 1.18; T = 288.15; M = 2.016e-3; B = 14.5e-6; R = 8.314462618; g = 1.41; A = pi*D^2/4; year = 0.06/(1 - 1.06^-40) + 0.01;
rho = @(p) 2*M*p/(R*T)./(1 + sqrt(1 + 4*B*p/(R*T))); Z = @(p) p./rho(p)*M/(R*T);
v = [];
for mt = 1:4
  q = mt*1e9/(8760*3600); Re = 4*q/(pi*D*8.75e-6);
  f = fzero(@(f) 1/sqrt(f) + 2*log10(0.05e-3/(3.71*D) + 2.51/(Re*sqrt(f))), [0.005 0.05]);
  far = @(p) integral(rho, p, 80e5, 'RelTol', 1e-12)*2*D/(f*(q/A)^2);
  station = @(p) q/M*g/(g - 1)*(Z(p) + Z(80e5))/2*R*T*((80e5/p)^((g - 1)/g) - 1)/0.76/1e6;
  cost = @(bar) (year*(1900*(0.7*0.6 + 0.3*3.4) + 1900e3/far(bar*1e5)*(3.4*station(bar*1e5) + 15))*1e6 + 100*8760*1900e3/far(bar*1e5)*station(bar*1e5))/(q*3600*8760);
  bar = fminbnd(cost, 20, 79, optimset('TolX', 1e-9)); v = [v cost(bar)];
end
[~, p] = ode45(@(x, p) -f*(q/A)^2/(2*D*rho(p)), [0 far(bar*1e5)], 80e5, odeset('RelTol', 1e-10, 'AbsTol', 1));
v = [v p(end)/1e5];
'''
O['electrolyzers-power-grid-congestion']='''% Second calculation, written separately: the site factor by halving an interval, the growth for 2,000 hours with fzero.
'''+W+'''hour = mod((0:8759)', 24); need = (17809 + 3107 + 1411)/8.76*(0.85 + 0.3*(hour >= 8 & hour < 20));
W = 3106.6 + 1496.3 + 406.9; S = 3312.7 + 503.6 + 206; real = (6463.7 + 3239.1 + 769.8)*1000/W;
curve = @(s) 0.88*(s >= 3 & s <= 25).*min((s.^3 - 27)/(12^3 - 27), 1);
low = 1; high = 2;
for j = 1:80
  k = (low + high)/2;
  if sum(curve(k*air)) < real, low = k; else, high = k; end
end
pv = max(0.86*sun/1000.*(1 - 0.004*(temp + 0.03*sun - 25)), 0); pv = pv*(4193.3 + 573 + 232.9)*1000/S/sum(pv);
over = @(g, line) max(g*(W*curve(k*air) + S*pv) - need - line, 0); hours = @(g) sum(min(over(g, 4000), 500))/500;
v = [hours(2) hours(3) hours(4) sum(over(2, 4000))/1e6 sum(over(2, 4600))/1e6 fzero(@(g) hours(g) - 2000, [1.5 4], optimset('TolX', 1e-12))];
'''
O['backup-plant-wind-solar-battery']='''% Second calculation. The battery is followed hour by hour. GNU Octave solves two weeks with GLPK and MATLAB with linprog (Optimization Toolbox).
'''+W+'''s = air*1.2^0.14; wind = 0.88*(s >= 3 & s <= 25).*min((s.^3 - 27)/(11^3 - 27), 1);
pv = max(0.86*sun/1000.*(1 - 0.004*(temp + 0.03*sun - 25)), 0); made = 50*wind/mean(wind) + 50*pv/mean(pv);
v = [];
for job = [1 1.5 2 1; 400 400 400 0]                    % times the energy, MWh of the battery
  supply = job(1)*made; level = job(2)/2;
  for year = 1:2
    total = 0;
    for k = 1:8760
      gap = 100 - supply(k);
      if gap < 0
        level = min(job(2), level + 0.9*min(-gap, 100));
      else
        out = min(gap, level); level = level - out; total = total + gap - out;
      end
    end
  end
  v = [v total];
end
sums = [0; cumsum(made)]; [~, first] = min(sums(337:end) - sums(1:end-336)); x = made(first:first + 335);
n = 336; I = speye(n); Z = sparse(n, n); before = sparse(1:n, [n 1:n-1], 1, n, n);
A = [-I I Z ones(n, 1); -0.9*I I I - before sparse(n, 1)]; b = [100 - x; zeros(n, 1)]; goal = [zeros(3*n, 1); 1];
low = zeros(3*n + 1, 1); high = [100*ones(2*n, 1); 400*ones(n, 1); 1e4];
if exist('OCTAVE_VERSION', 'builtin')
  [~, z] = glpk(goal, A, b, low, high, [repmat('L', 1, n) repmat('S', 1, n)], repmat('C', 1, 3*n + 1), 1);
else
  [~, z] = linprog(goal, -A(1:n, :), -b(1:n), A(n+1:end, :), b(n+1:end), low, high);
end
v = [v z];
'''
O['hydrogen-pipeline-waiting-cost']='''% Second calculation. The years of waiting are the zero of the cost difference, and interest is integrated over time.
'''+RD+'''id = fopen(fullfile(here, 'data', 'prices_2025.csv')); c = textscan(id, '%s %f', 'Delimiter', ',', 'HeaderLines', 1); fclose(id); price = c{2}; assert(numel(price) == 8760)
build = 54/8760*2000; run = 54*mean(price)/1000 + 0.03*build; tol = optimset('TolX', 1e-12);
worth = @(a, b) integral(@(t) 1.07.^(-t), a, b, 'RelTol', 1e-12);   % EUR today for 1 EUR per year
road = @(eur, t) eur*worth(0, t) + 5*worth(t, 20); own = @(t) build + run*worth(0, t) + min(run, 5)*worth(t, 20);
v = [];
for eur = [7 8 9 11], v = [v fzero(@(t) own(t) - road(eur, t), [0.01 19.9], tol)]; end
v = [v road(9, 8) own(8)];
'''
O['hydrogen-truck-station-queue']='''% Second calculation. The queue comes from its balance equations with room for 150 trucks, the store from the running sum.
v = []; jobs = [6 3; 6 4; 6 5; 3 2];                    % trucks per hour, dispensers. Each dispenser fills 3 trucks per hour
for j = 1:4
  come = jobs(j, 1); c = jobs(j, 2); m = 150; A = zeros(m + 1);
  for i = 0:m-1, A(i+2, i+1) = come; A(i+1, i+2) = 3*min(i + 1, c); end
  A = A - diag(sum(A, 1)); A(end, :) = 1; p = A \\ [zeros(m, 1); 1];
  v = [v max((0:m) - c, 0)*p/come*60];
end
shape = [ones(1, 6) 12*ones(1, 3) 2*ones(1, 7) 12*ones(1, 3) 2*ones(1, 3) 1 1]/100; level = [0 cumsum(2000/24 - 2000*shape)];
v = [v max(level) - min(level)];
'''
O['metal-hydride-tank-heat-transfer']='''% Second calculation, written separately: bedtime.m puts the nodes on the edges of the cells and has its own time steps. No toolbox needed.
addpath(fileparts(mfilename('fullpath')));
v = [bedtime(1, 0.01, 2.4, 1000) bedtime(0, 0.01, 2.4, 1000) bedtime(1, 0.02, 19, 1000) bedtime(0, 0.02, 19, 1000) bedtime(1, 0.01, 2.4, 20) bedtime(0, 0.01, 2.4, 20)];
'''
for n,t in O.items(): (N/n/'matlab/check.m').write_text(t+TAIL)
(N/'metal-hydride-tank-heat-transfer/matlab/bedtime.m').write_text('''function t = bedtime(fill, L, k, h)
% Seconds until 90 % of a layer with the thickness L is filled (fill = 1) or emptied (fill = 0). Water or air at 20 C, 10 or 1 bar.
% Linearly implicit steps of second order (Rosenbrock, ROS2) with control of the step size.
n = 41;
if fill, p = 10; x0 = 0; goal = 0.9; else, p = 1; x0 = 1; goal = 0.1; end
y = [20*ones(n, 1); x0*ones(n, 1)]; F = @(y) layer(y, fill, p, L, k, h, n);
t = 0; dt = 1e-4; g = 1 + 1/sqrt(2); I = eye(2*n); scale = [10*ones(n, 1); ones(n, 1)]; old = filled(y, n) - goal; tol = 1e-3;
while t < 4e5
  f0 = F(y); J = zeros(2*n); d = 1e-6*scale;
  for c = 1:3                                           % only neighbours count, so three groups of columns are enough
    for b = 0:1
      q = c:3:n; e = zeros(2*n, 1); e(q + b*n) = d(q + b*n); df = F(y + e) - f0;
      for i = q, rows = [max(1, i - 1):min(n, i + 1), i + n]; J(rows, i + b*n) = df(rows)/d(i + b*n); end
    end
  end
  while true
    A = I - g*dt*J; k1 = A\\f0; k2 = A\\(F(y + dt*k1) - 2*k1); new = y + dt*(1.5*k1 + 0.5*k2);
    err = max(abs(dt*(k1 + k2)/2)./scale); if err <= tol, break; end
    dt = dt*max(0.2, 0.8*sqrt(tol/err));
  end
  now = filled(new, n) - goal;
  if old*now <= 0, t = t + dt*old/(old - now); return; end
  t = t + dt; y = new; old = now; dt = dt*min(2, 0.8*sqrt(tol/max(err, 1e-12)));
end
error('goal not reached');
end

function dy = layer(y, fill, p, L, k, h, n)
R = 8.314462; rho = 3582; w = 95/7164; cp = 419; dz = L/(n - 1);
c = y(1:n); x = y(n+1:2*n); T = c + 273.15; pd = exp(-30800./(R*T) + 108/R);
if fill
  r = 59.187*exp(-21179.6./(R*T)).*max(log(p./(pd*exp(0.2))), 0).*(1 - x);
else
  r = 9.57*exp(-16473./(R*T)).*min((p - pd)./pd, 0).*x;
end
flux = [h*(20 - c(1)); k*(c(1:n-1) - c(2:n))/dz; 0]; size1 = [dz/2; dz*ones(n-2, 1); dz/2];
dy = [(-diff(flux)./size1 + rho*w*30800/2.01588e-3*r)/(rho*cp); r];
end

function m = filled(y, n)
x = y(n+1:2*n); m = (sum(x) - (x(1) + x(n))/2)/(n - 1);
end
''')
import shutil
shutil.rmtree(N/'metal-hydride-tank-heat-transfer/gams',ignore_errors=True)
