from pathlib import Path
exec(Path('/home/user/new_mk.py').read_text().split("REPO={}")[0])
N=Path('/home/user/new3'); C={}; G={}; O={}
CP='''    try:
        from CoolProp.CoolProp import PropsSI
'''
CE='''    except ImportError:
        skip("CoolProp", "not installed")
'''
SM='Prices: Bundesnetzagentur, SMARD.de, CC BY 4.0.'; ER='Weather: ERA5, Open-Meteo.com, CC BY 4.0.'
OUT=lambda x: f'File f /"%out%"/; put f; put {x}; putclose;\n'
READ=lambda f,fmt,names: f"id = fopen(fullfile(here, 'data', '{f}')); c = textscan(id, '%s {fmt}', 'Delimiter', ',', 'HeaderLines', 1); fclose(id); "+' '.join(f'{n} = c{{{i+2}}};' for i,n in enumerate(names))+'\n'
TOP='here = fileparts(fileparts(mfilename(\'fullpath\')));\n'; PR=READ('prices_2025.csv','%f',['price'])
LPS="""if exist('OCTAVE_VERSION', 'builtin')
  [~, z] = glpk(goal, A, b, low, high, repmat('S', 1, numel(b)), repmat('C', 1, numel(goal)), 1);
else
  [~, z] = linprog(goal, [], [], A, b, low, high);
end
"""
n='hydrogen-truck-liquid-or-gas'
C[n]=dict(data='''def gams_data():
    return f"Scalar meanPrice / {float(m.PRICE.mean())!r} /;\\n"


GAMS_JOBS = [((f"--truck={m.LOAD[k]:.0f}", f"--day={d}"), [(f"km, {m.LOAD[k]:,.0f} kg per truck, {int(d):,} kg made per day", RES["km"][d][k], 1e-6)]) for d in RES["km"] for k in ("new", "old")]
OTHER = [("kWh of power to compress 1 kg", RES["compression_kwh"], 1e-8)] + [(f"km, {m.LOAD[k]:,.0f} kg per truck, {int(d):,} kg made per day", RES["km"][d][k], 1e-8) for d in RES["km"] for k in ("new", "old")]''',more=CP+'''        real, p = 0.0, [30e5 * (500 / 30) ** (i / 3) for i in range(4)]
        for low, high in zip(p, p[1:]):
            start, s = (PropsSI(x, "P", low, "T", 303.15, "Hydrogen") for x in "HS")
            real += (PropsSI("H", "P", high, "S", s, "Hydrogen") - start) / 0.75 / 0.95 / 3.6e6
        add("CoolProp", "kWh of power to compress 1 kg, from the enthalpy", real, m.squeeze(), 0.03)
'''+CE)
G[n]=f'''$title Liquid or compressed hydrogen: the distance at which both ways cost the same, as two equations (linear program)
* data.gms is written by check.py and holds the mean price of power in 2025. {SM}
$if not set out $set out out.txt
$if not set truck $set truck 1000
$if not set day $set day 10000
$include data.gms
Set s "stages of the compressor" /1*3/;
Scalar ratio, yearly, gasKwh, plant;
ratio = (500/30)**(1/3); yearly = 0.07/(1 - 1.07**(-20)) + 0.03;
gasKwh = sum(s, 1.41/0.41*4.1242*303.15*(ratio**(0.41/1.41) - 1) + 5.7e-4*4.1242*303.15*30*(ratio**ord(s) - ratio**(ord(s) - 1)))/0.75/0.95/3600;
plant = 50e6*(%day%/6000)**(log(16)/log(200/6))*yearly/(%day%*365);
Free Variables km, eur; Equations liquid, gas;
liquid.. eur =e= 11*meanPrice/1000 + plant + 2*2.5*km/3500;
gas..    eur =e= gasKwh*meanPrice/1000 + 0.35 + 2*2.5*km/%truck%;
Model road /all/; Solve road using lp minimizing eur; abort$(road.modelStat <> 1) "no optimal solution";
'''+OUT('km.l:0:8 /')
O[n]='% Second calculation. The work of the compressor is added up over many small steps of pressure, and two linear equations give the distance. No toolbox needed.\n'+TOP+PR+'''assert(numel(price) == 8760)
rate = 0.07/(1 - 1.07^-20) + 0.03; T = 303.15; R = 4.1242; q = 30*(500/30).^((0:3)/3); work = 0;
for i = 1:3   % integral of dp/rho: ideal gas that warms up, plus the term of the real gas
  work = work + integral(@(p) R*T*(p/q(i)).^(0.41/1.41)./p + 5.7e-4*R*T, q(i), q(i + 1), 'RelTol', 1e-11, 'AbsTol', 1e-11)/0.75/0.95/3600;
end
v = work;
for day = [10000 50000]
  liquid = 11*mean(price)/1000 + 50e6*(day/6000)^(log(16)/log(200/6))*rate/(day*365); gas = work*mean(price)/1000 + 0.35;
  for truck = [1000 350], x = [1 -5/3500; 1 -5/truck]\\[liquid; gas]; v = [v x(2)]; end
end
'''
n='electrolyzer-size-and-oxygen'
C[n]=dict(data=s('series("price", m.PRICE[m.TWO_WEEKS])')+'''


GAMS_JOBS = [((), [("EUR for power in two weeks, 30 MW, minus the value of the oxygen", RES["two_weeks"], 1e-7)])]
OTHER = [(f"EUR per kg for power and plant, {k} MW", RES["size"][k]["total_eur_kg"], 1e-8) for k in ("20", "25", "30", "40")] + [("EUR per kW up to which 30 MW pay off", RES["limit_eur_kw"], 1e-8), ("EUR per kg of hydrogen for the oxygen", RES["oxygen_eur_kg"], 1e-8)]''',more='')
G[n]=f'''$title A plant with 30 MW that needs 200 full hours in two weeks, and its oxygen (linear program)
* data.gms is written by check.py and holds the price. {SM}
$if not set out $set out out.txt
Set t "hours" /t001*t336/;
$include data.gms
Positive Variables power(t), oxygen(t); Free Variable z; Equations goal, need, split(t);
goal..     z =e= sum(t, price(t)*(power(t) - 0.25*oxygen(t)));
need..     sum(t, power(t)) =e= 200*30;
split(t).. oxygen(t) =e= power(t)/54*31.998/2/2.016;
power.up(t) = 30;
Model plant /all/; Solve plant using lp minimizing z; abort$(plant.modelStat <> 1) "no optimal solution";
'''+OUT('z.l:0:8 /')
O[n]='% Second calculation. The plant takes the cheapest hours up to a price limit, which is found by halving an interval. No toolbox needed.\n'+TOP+PR+'''assert(numel(price) == 8760)
rate = 0.07/(1 - 1.07^-20) + 0.03; need = 2900*54; v = []; power = zeros(1, 4); size = [20 25 30 40];
for i = 1:4
  low = min(price); high = max(price);
  for j = 1:100, x = (low + high)/2; if sum(price <= x)*size(i) < need, low = x; else, high = x; end, end
  below = price < high - 1e-9;                                          % these hours are used in full, the rest comes at the limit price
  power(i) = (sum(price(below))*size(i) + (need - sum(below)*size(i))*high)/need*0.054;
  v = [v power(i) + size(i)*1000*2000*rate/2.9e6];
end
v = [v (power(1) - power(3))*2900/10/rate, 31.998/4.032*0.25*power(1)/54];
'''
n='offshore-wind-surplus-steam'
C[n]=dict(data=s('series("price", m.PRICE[m.TWO_WEEKS]) + series("extra", m.surplus(200, 0.0, m.TWO_WEEKS)[2]) + f"Scalar steam / {m.STEAM!r} /;\\n"')+'''


GAMS_JOBS = [((), [("EUR from the surplus of two weeks, boiler with 76 MW", RES["two_weeks"], 1e-7)])]
OTHER = [(f"share of the need covered by {c} MW", RES["contract"][c]["cover"], 1e-8) for c in ("100", "150", "200", "300")] + [("EUR per MWh of surplus at the market, 200 MW", RES["contract"]["200"]["market_eur_mwh"], 1e-8),
         ("MW of the best boiler, 200 MW", RES["contract"]["200"]["boiler_mw"], 1e-9), ("EUR per MWh of surplus with this boiler", RES["contract"]["200"]["with_steam_eur_mwh"], 1e-8), ("t of CO2 saved per year", RES["contract"]["200"]["co2_t"], 1e-8)]''',more='')
G[n]=f'''$title Surplus wind power to the market, into steam or switched off, two weeks (linear program)
* data.gms is written by check.py and holds price, surplus and the value of steam. {SM} {ER}
$if not set out $set out out.txt
Set t "hours" /t001*t336/;
$include data.gms
Positive Variables market(t), heat(t), off(t); Free Variable z; Equations goal, balance(t);
goal..       z =e= sum(t, price(t)*market(t) + steam*heat(t));
balance(t).. market(t) + heat(t) + off(t) =e= extra(t);
heat.up(t) = 76;
Model site /all/; Solve site using lp maximizing z; abort$(site.modelStat <> 1) "no optimal solution";
'''+OUT('z.l:0:8 /')
O[n]='% Second calculation. Every size of the boiler is tried in steps of 1 MW. No toolbox needed.\n'+TOP+PR+READ('wind_2025.csv','%f',['wind'])+'''assert(numel(price) == 8760 && numel(wind) == 8760)
curve = @(w) 0.88*(w >= 3 & w <= 25).*min((w.^3 - 27)/(12^3 - 27), 1); low = 1; high = 2;
for j = 1:80, k = (low + high)/2; if sum(curve(k*wind)) < 3700, low = k; else, high = k; end, end
sea = curve(k*wind); v = [];
for c = [100 150 200 300], v = [v sum(min(c*sea, 100))/876000]; end
extra = max(200*sea - 100, 0); gas = 35 + 56.1*3.6/1000*80; steam = 0.99/0.92*gas; rent = 150000*(0.07/(1 - 1.07^-20) + 0.03); best = -inf;
for b = 0:100
  s = min(extra, b).*(price < steam); eur = sum(s)*steam + sum((extra - s).*max(price, 0));
  if eur - b*rent > best, best = eur - b*rent; row = [b eur/sum(extra) sum(s)*0.99/0.92*56.1*3.6/1000]; end
end
v = [v sum(extra.*max(price, 0))/sum(extra) row];
'''
n='hydrogen-gas-network-blending'
C[n]=dict(data=s('series("made", m.made()[m.TWO_WEEKS]) + series("room", (m.home() * m.share(0.2) / m.H2_KG)[m.TWO_WEEKS])')+'''


GAMS_JOBS = [((), [("homes for two weeks in July, 20 % by volume", RES["two_weeks"], 1e-6)])]
OTHER = [(f"homes, limit of {float(k):.0%} by volume", RES["homes"][k], 1e-9) for k in ("0.05", "0.1", "0.2")] + [("homes without a tank, limit of 20 %", RES["tank"]["0"], 1e-9), ("kg of hydrogen per year", RES["kg"], 1e-8), ("homes by the mean of the year", RES["homes_by_the_mean"], 1e-8)]''',more='')
G[n]=f'''$title Fewest homes that take all the hydrogen with 20 % by volume, two weeks in July (linear program)
* data.gms is written by check.py and holds the hydrogen per hour and the room for it per home. {ER}
$if not set out $set out out.txt
Set t "hours" /t001*t336/;
$include data.gms
Positive Variables into(t), level(t), homes; Free Variable z; Equations goal, tank(t), limit(t);
goal..     z =e= homes;
tank(t)..  level(t) =e= level(t-1) + made(t) - into(t);
limit(t).. into(t) =l= homes*room(t);
level.up(t) = 550;
Model network /all/; Solve network using lp minimizing z; abort$(network.modelStat <> 1) "no optimal solution";
'''+OUT('z.l:0:8 /')
O[n]='% Second calculation of the homes, hour by hour, for three limits and once without a tank. No toolbox needed.\n'+TOP+READ('weather_2025.csv','%f %f',['temp','sun'])+'''assert(numel(sun) == 8760)
h = repmat((0:23)', 365, 1); cold = repelem(max(16 - mean(reshape(temp, 24, []), 1), 0), 24)'.*(h >= 6 & h < 22); hot = double(h >= 6 & h < 23);
use = 35.9/3.6*(250*hot/sum(hot) + 450*cold/sum(cold)); made = min(max(0.86*sun/1000.*(1 - 0.004*(temp + 0.03*sun - 25)), 0), 0.5)*1000/54; v = [];
for run = [0.05 0.1 0.2 0.2; 550 550 550 0]
  part = run(1)*10.8/(run(1)*10.8 + (1 - run(1))*35.9); low = 0; high = 2^17;
  while high - low > 1
    homes = floor((low + high)/2); step = [made; made] - homes*part/33.33*[use; use]; level = 0; full = false;
    for t = 1:17520
      level = max(level + step(t), 0);
      if level > run(2), if t > 8760 && level - run(2) > 1e-9, full = true; break, end, level = run(2); end
    end
    if full, low = homes; else, high = homes; end
  end
  v = [v high];
end
v = [v sum(made) sum(made)*33.33/(sum(use)*part)];
'''
n='hydrogen-forklift-station-buffer'
C[n]=dict(data=s('series("price", m.PRICE[:336]) + series("need", m.fills()[:336]) + f"Scalar top / {RES[\'mw\'] * 1000 / m.KWH!r} /;\\n"')+'''


GAMS_JOBS = [((), [("EUR for power in two weeks, store for 300 kg", RES["two_weeks"], 1e-7)] + [(f"MW of the smallest plant, store for {k} kg", RES["peak"][k], 1e-7) for k in ("50", "100", "200", "400")])]
OTHER = [(f"MW of the smallest plant, store for {k} kg", RES["peak"][k], 1e-8) for k in ("0", "50", "100", "200", "400")] + [("g of CO2 per kWh over the year", RES["grid_mean"], 1e-8), ("kg of CO2 per kg if made when it is used", RES["run"]["when it is used"]["co2"], 1e-8),
         ("EUR for power in two weeks, store for 300 kg", RES["two_weeks"], 1e-7)]''',more='')
G[n]=f'''$title A hydrogen station for forklifts: cheapest hours in two weeks, and the smallest plant for four stores (linear programs)
* data.gms is written by check.py and holds price, need and the size of the plant in kg per hour. {SM}
$if not set out $set out out.txt
Set t "hours" /t001*t336/, w(t) "one week from Monday" /t121*t288/, k "stores" /1*4/; Alias (t, u);
$include data.gms
Parameter size(k) / 1 50, 2 100, 3 200, 4 400 /, peak(k); Scalar room;
Positive Variables made(t), level(t), rate; Free Variable z; Equations cost, store(t), power, week(t), most(t);
cost..          z =e= sum(t, price(t)*made(t))*57.1/1000;
store(t)..      level(t) =e= level(t-1) + 150$(ord(t) = 1) + made(t) - need(t);
power..         z =e= rate*57.1/1000;
week(w(t))..    level(t) =e= level(t-1)$w(t-1) + sum(u$(ord(t) = 121 and ord(u) = 288), level(u)) + made(t) - need(t);
most(w(t))..    made(t) =l= rate;
Model small /power, week, most/, cheap /cost, store/;
loop(k, level.up(t) = size(k); Solve small using lp minimizing z; abort$(small.modelStat <> 1) "no optimal solution"; peak(k) = z.l);
level.up(t) = 300; made.up(t) = top; level.fx('t336') = 150;
Solve cheap using lp minimizing z; abort$(cheap.modelStat <> 1) "no optimal solution";
'''+OUT('z.l:0:8 /; loop(k, put peak(k):0:10 /)')
O[n]='% Second calculation. The store that a plant needs is the largest rise of the missing hydrogen. GNU Octave solves two weeks with GLPK and MATLAB with linprog (Optimization Toolbox).\n'+TOP+PR+READ('generation_2025.csv','%f %f %f %f %f',['g1','g2','g3','g4','g5'])+'''assert(numel(price) == 8760 && numel(g5) == 8760)
t = (0:8759)'; h = mod(t, 24); part = double(h >= 6 & h < 22) + 2*double(h == 6 | h == 13 | h == 14 | h == 21);
need = 230*25/17*part.*(mod(floor(t/24) + 2, 7) < 5)/24; week = need(121:288); v = max(week)*0.0571;
for store = [50 100 200 400]
  low = mean(week); high = max(week);
  for j = 1:80
    rate = (low + high)/2; missing = [0; cumsum([week; week] - rate)];
    if max(missing - cummin(missing)) > store, low = rate; else, high = rate; end
  end
  v = [v high*0.0571];
end
co2 = 1119*g1 + 860*g2 + 394*g3 + 860*g4; all = g1 + g2 + g3 + g4 + g5;
v = [v sum(co2)/sum(all) sum(need.*co2./all)/sum(need)*0.0571];
n = 336; I = speye(n); D = I - sparse(2:n, 1:n-1, 1, n, n); A = [-I D]; b = -need(1:n); b(1) = b(1) + 150;
goal = [price(1:n)*0.0571; zeros(n, 1)]; low = zeros(2*n, 1); high = [2*mean(week)*ones(n, 1); 300*ones(n, 1)]; low(2*n) = 150; high(2*n) = 150;
'''+LPS+'v = [v z];\n'
for n,d in C.items():
    (N/n/'check.py').write_text(CHECK.replace('@DATA@',d['data']).replace('@KIND@','lp').replace('@SOLVERS@','("CPLEX", "HIGHS")').replace('@MORE@',d['more']))
    (N/n/'gams/model.gms').write_text(G[n]); (N/n/'matlab/check.m').write_text(O[n]+TAIL)
