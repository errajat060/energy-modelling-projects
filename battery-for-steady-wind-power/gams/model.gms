$title Most wind power that a battery can move to a steady user, two weeks (linear program)
* data.gms is written by check.py and holds wind power minus need, and the size of the battery. Weather: ERA5, Open-Meteo.com, CC BY 4.0.
$if not set out $set out out.txt
Set t "hours" /t001*t336/;
$include data.gms
Positive Variables into(t), taken(t), level(t); Free Variable z; Equations goal, store(t);
goal..     z =e= sum(t, taken(t));
store(t).. level(t) =e= level(t-1) + 0.88*into(t) - taken(t);
into.up(t) = min(size/4, max(0, gap(t))); taken.up(t) = min(size/4, max(0, -gap(t))); level.up(t) = size;
Model battery /all/; Solve battery using lp maximizing z; abort$(battery.modelStat <> 1) "no optimal solution";
File f /"%out%"/; put f; put z.l:0:8 /; putclose;
