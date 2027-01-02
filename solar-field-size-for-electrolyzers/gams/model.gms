$title Best size of panels and electrolyzers, every 26th hour of the year (linear program)
* data.gms is written by check.py and holds the output of 1 MW of panels. Weather: ERA5, Open-Meteo.com, CC BY 4.0.
$if not set out $set out out.txt
Set t "hours" /t001*t336/;
$include data.gms
* the plants are sized so that they make 1 MWh of use per hour on average
Scalar rent; rent = 0.07/(1 - 1.07**(-20));
Positive Variables cells, panels, used(t); Free Variable z; Equations goal, need, limit(t), sky(t);
goal..     z =e= (2000000*(rent + 0.03)*cells + 700000*(rent + 0.015)*panels)*0.054/8760;
need..     sum(t, used(t)) =e= card(t);
limit(t).. used(t) =l= cells;
sky(t)..   used(t) =l= sun(t)*panels;
Model field /all/; Solve field using lp minimizing z; abort$(field.modelStat <> 1) "no optimal solution";
File f /"%out%"/; put f; put z.l:0:10 /; putclose;
