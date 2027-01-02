$title A hydrogen station for forklifts: cheapest hours in two weeks, and the smallest plant for four stores (linear programs)
* data.gms is written by check.py and holds price, need and the size of the plant in kg per hour. Prices: Bundesnetzagentur, SMARD.de, CC BY 4.0.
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
File f /"%out%"/; put f; put z.l:0:8 /; loop(k, put peak(k):0:10 /); putclose;
