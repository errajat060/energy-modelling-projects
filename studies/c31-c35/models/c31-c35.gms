$title C31 to C35 calculated a second time in GAMS (linear programs)
* Independent academic models. No affiliation or endorsement.
* Power prices: Bundesnetzagentur, SMARD.de, CC BY 4.0. Assumed values are listed in models.py.
* The hourly models cover two weeks, so that they fit into a small licence. data.gms is written by check.py.
$if not set out $set out out.txt
$include data.gms

Scalar gas "EUR per MWh of gas with its CO2"; gas = 35 + 56.1*3.6/1000*80;

* C31: 150 full hours of power in two weeks at the lowest cost
Positive Variable run(t); Free Variable z31; Equations goal31, hours31;
goal31..  z31 =e= sum(t, price(t)*run(t));
hours31.. sum(t, run(t)) =e= 150;
run.up(t) = 1;
Model m31 /goal31, hours31/; Solve m31 using lp minimizing z31;
abort$(m31.modelStat <> 1) "C31 has no optimal solution";

* C32: 1 t of methanol with a cold or a hot electrolyzer. Steam comes from the reactor or from a gas boiler
Scalar h2, steamNeed; h2 = 3*2.016/32.042; steamNeed = 18.015/2.016*(2745.9 - 84)/3600;
Positive Variables cold, hot, own, bought; Free Variable z32; Equations goal32, make32, steam32;
goal32..  z32 =e= meanPrice*(54*cold + 40*hot) + gas/0.92*bought;
make32..  cold + hot =e= h2;
steam32.. own + bought =e= steamNeed*hot;
own.up = 49.5/32.042/3.6;
Model m32 /goal32, make32, steam32/; Solve m32 using lp minimizing z32;
abort$(m32.modelStat <> 1) "C32 has no optimal solution";

* C33: smallest tank for 84 days in steps of 6 hours. Every second ship is 7 days late
Set q /q1*q336/; Parameter ship(q);
ship(q) = 30000$(mod(ord(q) - 1, 146) = 0) + 30000$(mod(ord(q) - 1, 146) = 73 + 28);
Positive Variables level(q), first, size33; Free Variable z33; Equations goal33, stock33(q), full33(q);
goal33..    z33 =e= size33;
stock33(q).. level(q) =e= level(q-1) + first$(ord(q) = 1) + ship(q) - 600000/365/4;
full33(q)..  level(q) + 600000/365/4 =l= size33;
Model m33 /goal33, stock33, full33/; Solve m33 using lp minimizing z33;
abort$(m33.modelStat <> 1) "C33 has no optimal solution";

* C34: EUR earned in two weeks at a border point with 5,000 MW of gas. At most 2 % of the volume may be hydrogen
Positive Variables vh(t), vg(t); Free Variable z34; Equations goal34, heat34(t), limit34(t);
goal34..     z34 =e= sum(t, (gas - price(t)*54/33.33)*10.8*vh(t));
heat34(t)..  10.8*vh(t) + 35.9*vg(t) =e= 5000;
limit34(t).. 0.98*vh(t) =l= 0.02*vg(t);
Model m34 /goal34, heat34, limit34/; Solve m34 using lp maximizing z34;
abort$(m34.modelStat <> 1) "C34 has no optimal solution";

* C35: smallest store of the station, and the queue with four dispensers as a chain of states
Set h /h1*h24/; Parameter part(h);
part(h) = 0.02; part(h)$(ord(h) <= 6 or ord(h) >= 23) = 0.01; part(h)$((ord(h) >= 7 and ord(h) <= 9) or (ord(h) >= 17 and ord(h) <= 19)) = 0.12;
Positive Variables stock(h), size35; Free Variable z35; Equations goal35, stock35(h), full35(h);
goal35..     z35 =e= size35;
stock35(h).. stock(h) =e= stock(h--1) + 2000/24 - 2000*part(h);
full35(h)..  stock(h) =l= size35;
Model m35 /goal35, stock35, full35/; Solve m35 using lp minimizing z35;
abort$(m35.modelStat <> 1) "C35 has no optimal solution";
Set n "trucks at the station, more than 36 practically never happen" /n0*n36/; Positive Variable pi(n); Free Variable queue; Equations goalQ, flowQ(n), oneQ;
goalQ..   queue =e= sum(n, max(ord(n) - 1 - 4, 0)*pi(n))/6*60;
flowQ(n)$(ord(n) < card(n)).. 6*pi(n) =e= 3*min(ord(n), 4)*pi(n+1);
oneQ..    sum(n, pi(n)) =e= 1;
Model mq /goalQ, flowQ, oneQ/; Solve mq using lp minimizing queue;
abort$(mq.modelStat <> 1) "the queue has no solution";

File f /"%out%"/; put f;
put z31.l:0:8 / z32.l:0:8 / z33.l:0:6 / z34.l:0:6 / z35.l:0:8 / queue.l:0:8 /;
putclose;
