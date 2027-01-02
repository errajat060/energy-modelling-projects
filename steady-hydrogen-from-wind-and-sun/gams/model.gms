$title Most of a steady hydrogen need that wind, sun and a store can cover, two weeks (linear program)
* data.gms is written by check.py and holds the hydrogen per hour over the mean need. Weather: ERA5, Open-Meteo.com, CC BY 4.0.
$if not set out $set out out.txt
Set t "hours" /t001*t336/;
$include data.gms
Positive Variables used(t), level(t), spare(t); Free Variable z; Equations goal, store(t);
goal..     z =e= sum(t, used(t));
store(t).. level(t) =e= level(t-1) + made(t) - used(t) - spare(t);
used.up(t) = 1; level.up(t) = 24;
Model site /all/; Solve site using lp maximizing z; abort$(site.modelStat <> 1) "no optimal solution";
File f /"%out%"/; put f; put z.l:0:10 /; putclose;
