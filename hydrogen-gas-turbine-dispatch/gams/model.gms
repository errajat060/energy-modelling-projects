$title A gas power plant with starts and a smallest load, two weeks (mixed-integer program)
* data.gms is written by check.py and holds the price. Prices: Bundesnetzagentur, SMARD.de, CC BY 4.0.
$if not set out $set out out.txt
Set t "hours" /t001*t336/;
$include data.gms
$if not set cost $set cost 51.1568
Binary Variable run(t); Positive Variables load(t), start(t); Free Variable z; Equations goal, first(t), least(t), most(t);
* fuel in one hour: 800/0.626*(run/9 + 8/9*load), a line through half load (efficiency 10 % lower) and full load
goal..     z =e= sum(t, 800*load(t)*(price(t) - 3) - %cost%*800/0.626*(run(t)/9 + 8/9*load(t)) - 60*800*start(t));
first(t).. start(t) =g= run(t) - run(t-1);
least(t).. load(t) =g= 0.3*run(t);
most(t)..  load(t) =l= run(t);
Option optCr = 0, optCa = 0;
Model plant /all/; Solve plant using mip maximizing z; abort$(plant.modelStat <> 1) "no optimal solution";
File f /"%out%"/; put f; put z.l:0:8 /; putclose;
