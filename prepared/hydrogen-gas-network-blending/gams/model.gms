$title Fewest homes that take all the hydrogen with 20 % by volume, two weeks in July (linear program)
* data.gms is written by check.py and holds the hydrogen per hour and the room for it per home. Weather: ERA5, Open-Meteo.com, CC BY 4.0.
$if not set out $set out out.txt
Set t "hours" /t001*t336/;
$include data.gms
Positive Variables into(t), level(t), homes; Free Variable z; Equations goal, tank(t), limit(t);
goal..     z =e= homes;
tank(t)..  level(t) =e= level(t-1) + made(t) - into(t);
limit(t).. into(t) =l= homes*room(t);
level.up(t) = 550;
Model network /all/; Solve network using lp minimizing z; abort$(network.modelStat <> 1) "no optimal solution";
File f /"%out%"/; put f; put z.l:0:8 /; putclose;
