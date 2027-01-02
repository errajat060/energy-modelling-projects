$title Most power through a shared cable of 1,000 MW in two weeks, with a battery (linear program)
* data.gms is written by check.py and holds the power of wind and sun. Weather: ERA5, Open-Meteo.com, CC BY 4.0.
$if not set out $set out out.txt
Set t "hours" /t001*t336/;
$include data.gms
$if not set store $set store 1600
Positive Variables sent(t), into(t), taken(t), level(t); Free Variable z; Equations goal, split(t), stock(t);
goal..     z =e= sum(t, sent(t));
split(t).. sent(t) + into(t) - taken(t) =l= supply(t);
stock(t).. level(t) =e= level(t-1) + 0.9*into(t) - taken(t);
sent.up(t) = 1000; into.up(t) = 400; taken.up(t) = 400; level.up(t) = %store%;
Model cable /all/; Solve cable using lp maximizing z; abort$(cable.modelStat <> 1) "no optimal solution";
File f /"%out%"/; put f; put z.l:0:8 /; putclose;
