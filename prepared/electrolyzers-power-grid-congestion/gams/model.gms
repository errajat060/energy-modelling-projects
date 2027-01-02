$title 500 MW of electrolyzers south or north of a full line: two weeks (linear program)
* data.gms is written by check.py and holds made and need. Weather: ERA5, Open-Meteo.com, CC BY 4.0. Plants and demand: Terna.
$if not set out $set out out.txt
$if not set south $set south 1
Set t "hours" /t001*t336/;
$include data.gms
Positive Variables flow(t) "over the line", lost(t), southern(t) "power for electrolyzers", northern(t); Free Variable z;
Equations goal, south(t), north(t);
goal..     z =e= sum(t, lost(t));
south(t).. made(t) =l= need(t) + flow(t) + southern(t) + lost(t);
north(t).. northern(t) =l= flow(t);
flow.up(t) = 4000; southern.up(t) = 500*%south%; northern.up(t) = 500*(1 - %south%);
Model grid /all/; Solve grid using lp minimizing z; abort$(grid.modelStat <> 1) "no optimal solution";
File f /"%out%"/; put f; put z.l:0:6 /; putclose;
