$title Smallest backup plant for a steady need of 100 MW: the two weeks with the least wind and sun (linear program)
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
