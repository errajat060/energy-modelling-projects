$title C36 to C40 calculated a second time in GAMS
* Independent academic models. No affiliation or endorsement.
* Power prices: Bundesnetzagentur, SMARD.de, CC BY 4.0. Wind: ERA5, Open-Meteo.com, CC BY 4.0. Assumed values are listed in models.py.
* The hourly models cover two weeks, so that they fit into a small licence. data.gms is written by check.py.
$if not set out $set out out.txt
Set t /t001*t336/;
$include data.gms
option optCR = 0;

* C36: MWh used by one block or by eight blocks. The number of running blocks is a whole number
Scalar blocks; Integer Variable on(t); Positive Variable x(t); Free Variable z36; Equations goal36, low36(t), high36(t);
goal36..    z36 =e= sum(t, x(t));
low36(t)..  x(t) =g= 0.25*320/blocks*on(t);
high36(t).. x(t) =l= 320/blocks*on(t);
x.up(t) = west(t);
Model m36 /goal36, low36, high36/; Parameter used(*);
blocks = 1; on.up(t) = 1; Solve m36 using mip maximizing z36; abort$(m36.modelStat <> 1) "C36 has no optimal solution"; used('1') = z36.l;
blocks = 8; on.up(t) = 8; Solve m36 using mip maximizing z36; abort$(m36.modelStat <> 1) "C36 has no optimal solution"; used('8') = z36.l;

* C37: EUR lost by 1 MW that promises in every block of four hours to be able to use less or to use more
Set b /b01*b84/; Set in(b,t); in(b,t) = yes$(ceil(ord(t)/4) = ord(b));
Scalar worth; worth = 5000/54;
Positive Variables less(b), more(b), y(t); Free Variable z37; Equations goal37, one37(b), must37(b,t), may37(b,t);
goal37..             z37 =e= sum(t, (worth - price(t))*y(t));
one37(b)..           less(b) + more(b) =e= 1;
must37(b,t)$in(b,t)..  y(t) =g= less(b);
may37(b,t)$in(b,t)..   y(t) =l= 1 - more(b);
Model m37 /goal37, one37, must37, may37/; Solve m37 using lp maximizing z37; abort$(m37.modelStat <> 1) "C37 has no optimal solution";
Scalar lost; lost = sum(t, max(worth - price(t), 0)) - z37.l;

* C38: EUR for 15,000 MWh in two weeks with 100 MW, matched over the whole time or in every hour with 200 MW of wind
Positive Variable e(t); Free Variable z38; Equations goal38, need38; Parameter cost(*);
goal38.. z38 =e= sum(t, price(t)*e(t));
need38.. sum(t, e(t)) =e= 15000;
Model m38 /goal38, need38/;
e.up(t) = 100; Solve m38 using lp minimizing z38; abort$(m38.modelStat <> 1) "C38 has no optimal solution"; cost('month') = z38.l;
e.up(t) = min(100, 200*sea(t)); Solve m38 using lp minimizing z38; abort$(m38.modelStat <> 1) "C38 has no optimal solution"; cost('hour') = z38.l;

* C39: kilometres at which liquid and compressed hydrogen cost the same, as two equations

Free Variables dist, eur; Equations liquid39, gas39;
liquid39.. eur =e= 11*meanPrice/1000 + liquidPlant + 2*2.5*dist/3500;
gas39..    eur =e= gasKwh*meanPrice/1000 + 0.35 + 2*2.5*dist/1000;
Model m39 /liquid39, gas39/; Solve m39 using lp minimizing eur; abort$(m39.modelStat <> 1) "C39 has no solution";

* C40: EUR for power in two weeks with 30 MW and 200 full hours. Every kg of oxygen saves power for the separation of air
Positive Variables h(t), o(t); Free Variable z40; Equations goal40, need40, oxy40(t);
goal40..   z40 =e= sum(t, price(t)*(h(t) - 0.25*o(t)));
need40..   sum(t, h(t)) =e= 200*30;
oxy40(t).. o(t) =e= h(t)/54*31.998/2/2.016;
h.up(t) = 30;
Model m40 /goal40, need40, oxy40/; Solve m40 using lp minimizing z40; abort$(m40.modelStat <> 1) "C40 has no optimal solution";

File f /"%out%"/; f.pw = 400; put f;
put used('1'):0:6 / used('8'):0:6 / lost:0:8 / cost('month'):0:6 / cost('hour'):0:6 / dist.l:0:8 / z40.l:0:6 /;
putclose;
