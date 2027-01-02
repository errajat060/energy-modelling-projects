$title One large electrolyzer or many small blocks: MWh used in two weeks (mixed-integer program)
* The number of running blocks in every hour is a whole number. data.gms is written by check.py and holds the wind power in MW.
* Two weeks fit into a small GAMS licence. Wind: ERA5 from Open-Meteo.com, CC BY 4.0.
$if not set out $set out out.txt
Set t "hours" /t001*t336/;
$include data.gms
Scalar blocks "number of blocks", size "MW of the plant" /320/, lowest "smallest load of a block" /0.25/;
Integer Variable on(t) "running blocks"; Positive Variable x(t) "MW used"; Free Variable z;
Equations goal, low(t), high(t);
goal..    z =e= sum(t, x(t));
low(t)..  x(t) =g= lowest*size/blocks*on(t);
high(t).. x(t) =l= size/blocks*on(t);
x.up(t) = wind(t);
Model plant /all/; option optCR = 0; Parameter used(*);
blocks = 1; on.up(t) = 1; Solve plant using mip maximizing z; abort$(plant.modelStat <> 1) "no optimal solution"; used('1') = z.l;
blocks = 8; on.up(t) = 8; Solve plant using mip maximizing z; abort$(plant.modelStat <> 1) "no optimal solution"; used('8') = z.l;
File f /"%out%"/; put f; put used('1'):0:8 / used('8'):0:8 /; putclose;
