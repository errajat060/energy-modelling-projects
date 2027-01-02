from pathlib import Path
T=Path('/home/user/b3_check.py').read_text(); exec(T[:T.index("n='hydrogen-truck-liquid-or-gas'")]); N=Path('/home/user/new4'); SMIP={}
H=lambda title,note: f'$title {title}\n* data.gms is written by check.py{note}\n$if not set out $set out out.txt\nSet t "hours" /t001*t336/;\n$include data.gms\n'
n='electrolyzer-beside-gas-reformer'
C[n]=dict(data=s('series("price", m.PRICE[m.TWO_WEEKS])')+'''


GAMS_JOBS = [((f"--ramp={r}",), [(f"EUR saved in two weeks, reformer changes by {r:.0%} per hour", RES["ramp"][str(r)]["two_weeks"], 1e-7)]) for r in m.RAMPS]
OTHER = [("hours in which electrolysis is cheaper", RES["cheap_hours"], 1e-9), ("EUR saved per year, reformer can change at once", RES["ramp"]["1.0"]["saved_eur"], 1e-8)] + [(f"EUR saved in two weeks, reformer changes by {r:.0%} per hour", RES["ramp"][str(r)]["two_weeks"], 1e-7) for r in (0.1, 0.05, 0.02, 0.01)]''',more='')
G[n]=H('An electrolyzer next to a slow gas reformer, two weeks in May (linear program)',f' and holds the price. {SM}')+'''$if not set ramp $set ramp 0.05
Scalar route "EUR per t of hydrogen from natural gas"; route = 44.5*(35 + 56.1*3.6/1000*80);
Positive Variables electro(t), reformer(t); Free Variable z; Equations goal, need(t), up(t), down(t);
goal..                 z =e= route*3*card(t) - sum(t, 54*price(t)*electro(t) + route*reformer(t));
need(t)..              electro(t) + reformer(t) =e= 3;
up(t)$(ord(t) > 1)..   reformer(t) - reformer(t-1) =l= %ramp%*3;
down(t)$(ord(t) > 1).. reformer(t-1) - reformer(t) =l= %ramp%*3;
electro.up(t) = 1; reformer.up(t) = 3;
Model site /all/; Solve site using lp maximizing z; abort$(site.modelStat <> 1) "no optimal solution";
'''+OUT('z.l:0:8 /')
O[n]='% Second calculation. If the reformer can change at once, every hour stands alone. For two weeks, GNU Octave uses GLPK and MATLAB linprog (Optimization Toolbox).\n'+TOP+PR+'''assert(numel(price) == 8760)
route = 44.5*(35 + 56.1*3.6/1000*80); gain = route - 54*price; v = [sum(gain > 0) sum(max(gain, 0))];
n = 336; goal = -gain(2905:3240); D = sparse([1:n-1 1:n-1], [1:n-1 2:n], [-ones(1, n-1) ones(1, n-1)], n-1, n); A = [D; -D]; low = zeros(n, 1); high = ones(n, 1);
for ramp = [0.1 0.05 0.02 0.01]
  b = 3*ramp*ones(2*n - 2, 1);
  if exist('OCTAVE_VERSION', 'builtin')
    [~, z] = glpk(goal, A, b, low, high, repmat('U', 1, 2*n - 2), repmat('C', 1, n), 1);
  else
    [~, z] = linprog(goal, A, b, [], [], low, high);
  end
  v = [v -z];
end
'''
n='ammonia-cracking-hydrogen-yield'
C[n]=dict(data='''def gams_data():
    return ""   # this model needs no series


GAMS_JOBS = [((f"--swing={k}",), [(f"days of use in the store, demand swings by {float(k):.0%}", v, 1e-7)]) for k, v in RES["store_days"].items()]
OTHER = [(f"t of hydrogen per day, {k}", v["left_t_day"], 1e-7) for k, v in RES["cases"].items()] + [("kWh of heat per kg of hydrogen, gases leave at 150 C", RES["heat_kwh_kg"], 1e-7)]''',more=CP+'''        boil = (PropsSI("H", "T", 298.15, "P", 101325, "Ammonia") - PropsSI("H", "P", 101325, "Q", 0, "Ammonia")) / 1e6
        add("CoolProp", "MJ to boil 1 kg of ammonia and warm it to 25 C", boil, m.WARM_UP, 0.01)
        for gas, name in (("N2", "Nitrogen"), ("H2", "Hydrogen")):
            real = (PropsSI("HMOLAR", "T", 523.15, "P", 101325, name) - PropsSI("HMOLAR", "T", 298.15, "P", 101325, name)) / 1000
            add("CoolProp", f"kJ to warm 1 mol of {gas} from 25 to 250 C", real, m.warm(gas, 250.0), 0.01)
'''+CE)
G[n]='''$title Smallest store between a steady plant and a demand that changes with the season (linear program)
$if not set out $set out out.txt
$if not set swing $set swing 0.4
Set d "days" /d001*d365/; Parameter use(d) "use per day over the mean use"; use(d) = 1 + %swing%*cos(2*pi*(ord(d) - 1)/365);
Scalar make "the plant makes the mean"; make = sum(d, use(d))/card(d);
Positive Variables level(d), size; Free Variable z; Equations goal, store(d), limit(d);
goal..     z =e= size;
store(d).. level(d) =e= level(d--1) + make - use(d);
limit(d).. level(d) =l= size;
Model season /all/; Solve season using lp minimizing z; abort$(season.modelStat <> 1) "no optimal solution";
'''+OUT('z.l:0:10 /')
O[n]='''% Second calculation. The heat capacity of each gas is added up over the temperature by numerical integration. No toolbox needed.
cp = @(c, T) c(1) + c(2)*T/1e3 + c(3)*(T/1e3).^2 + c(4)*(T/1e3).^3 + c(5)./(T/1e3).^2;   % J/(mol K), NIST Chemistry WebBook
n2 = [28.98641 1.853978 -9.647459 16.63537 0.000117]; h2 = [33.066178 -11.363417 11.432816 -2.772874 -0.158558];
warm = @(c, T) integral(@(x) cp(c, x), 298.15, T)/1000;                                  % kJ/mol
heat = @(T) 1.370 + 0.122 + (45.90 + 0.5*warm(n2, T) + 1.5*warm(h2, T))/17.031;           % MJ per kg of ammonia
inside = 1.5*2.016/17.031; v = [];
for run = [25 100 150 250; 0 0.05 0.10 0.20], v = [v 28*inside*(1 - heat(run(1) + 273.15)/(1 - run(2))/(inside*119.96))]; end
v = [v heat(423.15)/inside/3.6];
'''
n='steady-hydrogen-from-wind-and-sun'
C[n]=dict(data=s('series("made", m.made(0.5)[m.TWO_WEEKS])')+'''


GAMS_JOBS = [((), [("hours of the need covered in two weeks, store for 24 hours", RES["two_weeks"], 1e-7)])]
OTHER = [(f"share covered, store for {h} hours", RES["store"][h], 1e-8) for h in ("0", "12", "24", "168")] + [(f"share covered, {name} only, store for {h} hours", RES["sun_part"][p][h], 1e-8) for p, name in (("1.0", "sun"), ("0.0", "wind")) for h in ("0", "24")]''',more='')
G[n]=H('Most of a steady hydrogen need that wind, sun and a store can cover, two weeks (linear program)',f' and holds the hydrogen per hour over the mean need. {ER}')+'''Positive Variables used(t), level(t), spare(t); Free Variable z; Equations goal, store(t);
goal..     z =e= sum(t, used(t));
store(t).. level(t) =e= level(t-1) + made(t) - used(t) - spare(t);
used.up(t) = 1; level.up(t) = 24;
Model site /all/; Solve site using lp maximizing z; abort$(site.modelStat <> 1) "no optimal solution";
'''+OUT('z.l:0:10 /')
O[n]='% Second calculation of the covered share, hour by hour for two years in a row. The second year counts. No toolbox needed.\n'+TOP+READ('weather_2025.csv','%f %f %f',['wind','temp','sun'])+'''assert(numel(sun) == 8760)
w = wind*1.2^0.14; air = 0.88*(w >= 3 & w <= 25).*min((w.^3 - 27)/(11^3 - 27), 1); pv = max(0.86*sun/1000.*(1 - 0.004*(temp + 0.03*sun - 25)), 0); v = [];
for run = [0.5 0.5 0.5 0.5 1 1 0 0; 0 12 24 168 0 24 0 24]
  made = min(run(1)*pv/mean(pv) + (1 - run(1))*air/mean(air), 2); level = 0; missing = 0;
  for t = 1:17520
    level = level + made(mod(t - 1, 8760) + 1) - 1;
    if level < 0, missing = missing - level*(t > 8760); level = 0; end
    level = min(level, run(2));
  end
  v = [v 1 - missing/8760];
end
'''
n='hydrogen-gas-turbine-dispatch'
C[n]=dict(kind='mip',data=s('series("price", m.PRICE[m.TWO_WEEKS])')+'''


GAMS_JOBS = [((f"--cost={m.fuel_price(v, h)!r}",), [(f"EUR earned in two weeks, {name}", RES["two_weeks"][k], 1e-6)]) for k, v, h, name in (("gas", 0.0, 0.0, "natural gas"), ("mix", 0.5, 4.0, "half hydrogen at 4 EUR/kg"))]
OTHER = [(f"{what}, {name}", RES[a][b][k] if b else RES[a][k], 1e-8) for a, b, name in (("gas", None, "natural gas"), ("price", "4.0", "half hydrogen at 4 EUR/kg"), ("volume", "1.0", "pure hydrogen at 4 EUR/kg"))
         for k, what in (("earned_eur", "EUR earned in 2025"), ("hours", "hours in operation"), ("starts", "starts"))]''',more='')
G[n]=H('A gas power plant with starts and a smallest load, two weeks (mixed-integer program)',f' and holds the price. {SM}')+'''$if not set cost $set cost 51.1568
Binary Variable run(t); Positive Variables load(t), start(t); Free Variable z; Equations goal, first(t), least(t), most(t);
* fuel in one hour: 800/0.626*(run/9 + 8/9*load), a line through half load (efficiency 10 % lower) and full load
goal..     z =e= sum(t, 800*load(t)*(price(t) - 3) - %cost%*800/0.626*(run(t)/9 + 8/9*load(t)) - 60*800*start(t));
first(t).. start(t) =g= run(t) - run(t-1);
least(t).. load(t) =g= 0.3*run(t);
most(t)..  load(t) =l= run(t);
Option optCr = 0, optCa = 0;
Model plant /all/; Solve plant using mip maximizing z; abort$(plant.modelStat <> 1) "no optimal solution";
'''+OUT('z.l:0:8 /')
O[n]='% Second calculation, forward in time. For each hour it keeps the best plan that ends with the plant off and the best one that ends with it on. No toolbox needed.\n'+TOP+PR+'''assert(numel(price) == 8760)
v = []; co2 = 56.1*3.6/1000;
for run = [0 0.5 1; 0 4 4]
  part = run(1)*10.8/(run(1)*10.8 + (1 - run(1))*35.9); cost = part*run(2)*1000/33.33 + (1 - part)*(35 + co2*80);
  full = 800*(price - 3) - 800/0.626*cost; small = 240*(price - 3) - 800/0.626*(1/9 + 8/9*0.3)*cost; gain = max(full, small);
  off = [0 0 0]; on = [-inf 0 0];                                  % EUR, hours and starts of both plans
  for t = 1:8760
    a = off + [-48000 0 1]; if on(1) >= a(1), a = on; end
    if on(1) > off(1), off = on; end
    on = a + [gain(t) 1 0];
  end
  if on(1) > off(1), off = on; end
  v = [v off];
end
'''
n='battery-for-steady-wind-power'
C[n]=dict(data=s('series("gap", (m.FARM * m.wind())[m.TWO_WEEKS] - RES["load_mw"]) + f"Scalar size / {4 * RES[\'load_mw\']!r} /;\\n"')+'''


GAMS_JOBS = [((), [("MWh from the battery in two weeks, 4 hours", RES["two_weeks"], 1e-7)])]
OTHER = [(f"share of the need covered, battery for {h} hours", RES["battery"][h]["covered"], 1e-8) for h in ("0", "4", "12", "48")] + [("EUR per MWh, surplus is lost otherwise, 4 hours", RES["battery"]["4"]["eur_mwh_lost"], 1e-8), ("EUR per MWh of the surplus at the market", RES["surplus_eur_mwh"], 1e-8)]''',more='')
G[n]=H('Most wind power that a battery can move to a steady user, two weeks (linear program)',f' and holds wind power minus need, and the size of the battery. {ER}')+'''Positive Variables into(t), taken(t), level(t); Free Variable z; Equations goal, store(t);
goal..     z =e= sum(t, taken(t));
store(t).. level(t) =e= level(t-1) + 0.88*into(t) - taken(t);
into.up(t) = min(size/4, max(0, gap(t))); taken.up(t) = min(size/4, max(0, -gap(t))); level.up(t) = size;
Model battery /all/; Solve battery using lp maximizing z; abort$(battery.modelStat <> 1) "no optimal solution";
'''+OUT('z.l:0:8 /')
O[n]='% Second calculation of the battery, hour by hour. It counts the power that is still missing. No toolbox needed.\n'+TOP+PR+READ('wind_2025.csv','%f',['wind'])+'''assert(numel(price) == 8760 && numel(wind) == 8760)
w = wind*1.64^0.14; power = 140*0.88*(w >= 3 & w <= 25).*min((w.^3 - 27)/(11^3 - 27), 1); need = mean(power); v = [];
for hours = [0 4 12 48]
  size_ = hours*need; level = 0; missing = 0;
  for t = 1:8760
    gap = power(t) - need;
    if gap > 0, level = min(level + 0.88*min(gap, size_/4), size_); else, x = min([-gap size_/4 level]); level = level - x; missing = missing - gap - x; end
  end
  v = [v 1 - missing/(8760*need)];
  if hours == 4, eur = 110*1000*size_*(0.07/(1 - 1.07^-20) + 0.015)/(sum(max(need - power, 0)) - missing); end
end
extra = max(power - need, 0); v = [v eur sum(extra.*price)/sum(extra)];
'''
n='solar-field-size-for-electrolyzers'
C[n]=dict(data=s('series("sun", m.solar()[::26][:336])')+'''


GAMS_JOBS = [((), [("EUR per kg with the best ratio, every 26th hour", RES["sample"], 1e-7)])]
OTHER = [(f"EUR per kg, {text}", RES["ratio"][k]["eur_kg"], 1e-7) for k, text in (("1", "1 MW of panels per MW"), ("plan", "1.7 MW of panels per MW"), ("best", "best ratio"), ("4", "4 MW of panels per MW"))] + [("EUR per kg with power from the grid", RES["with_grid"]["eur_kg"], 1e-8), ("best ratio of panels to electrolyzers", RES["ratio"]["best"]["ratio"], 1e-4)]''',more='')
G[n]=H('Best size of panels and electrolyzers, every 26th hour of the year (linear program)',f' and holds the output of 1 MW of panels. {ER}')+'''* the plants are sized so that they make 1 MWh of use per hour on average
Scalar rent; rent = 0.07/(1 - 1.07**(-20));
Positive Variables cells, panels, used(t); Free Variable z; Equations goal, need, limit(t), sky(t);
goal..     z =e= (2000000*(rent + 0.03)*cells + 700000*(rent + 0.015)*panels)*0.054/8760;
need..     sum(t, used(t)) =e= card(t);
limit(t).. used(t) =l= cells;
sky(t)..   used(t) =l= sun(t)*panels;
Model field /all/; Solve field using lp minimizing z; abort$(field.modelStat <> 1) "no optimal solution";
'''+OUT('z.l:0:10 /')
O[n]='% Second calculation. The best ratio is where one more MW of panels costs as much as it brings, found by halving an interval. No toolbox needed.\n'+TOP+READ('weather_2025.csv','%f %f',['temp','sun'])+'''assert(numel(sun) == 8760)
pv = max(0.86*sun/1000.*(1 - 0.004*(temp + 0.03*sun - 25)), 0); rent = 0.07/(1 - 1.07^-20); cells = 2e6*(rent + 0.03); panels = 7e5*(rent + 0.015);
hours = @(r) sum(min(r*pv, 1)); eur = @(r) (cells + r*panels)*0.054/hours(r); low = 1; high = 6;
for j = 1:80
  r = (low + high)/2; more = sum(pv(r*pv < 1));                       % hours that one more MW of panels adds
  if more*(cells + r*panels) > panels*hours(r), low = r; else, high = r; end
end
full = 260e6*0.08988*0.054/160; plan = 380/220;
v = [eur(1) eur(plan) eur(r) eur(4) (cells + plan*panels + (full - hours(plan))*80)*0.054/full r];
'''
for n,d in C.items():
    (N/n/'check.py').write_text(CHECK.replace('@DATA@',d['data']).replace('@KIND@',d.get('kind','lp')).replace('@SOLVERS@','("CPLEX", "HIGHS")').replace('@MORE@',d['more']))
    (N/n/'gams/model.gms').write_text(G[n]); (N/n/'matlab/check.m').write_text(O[n]+TAIL)
