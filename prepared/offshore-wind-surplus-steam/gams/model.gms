$title Surplus wind power to the market, into steam or switched off, two weeks (linear program)
* data.gms is written by check.py and holds price, surplus and the value of steam. Prices: Bundesnetzagentur, SMARD.de, CC BY 4.0. Weather: ERA5, Open-Meteo.com, CC BY 4.0.
$if not set out $set out out.txt
Set t "hours" /t001*t336/;
$include data.gms
Positive Variables market(t), heat(t), off(t); Free Variable z; Equations goal, balance(t);
goal..       z =e= sum(t, price(t)*market(t) + steam*heat(t));
balance(t).. market(t) + heat(t) + off(t) =e= extra(t);
heat.up(t) = 76;
Model site /all/; Solve site using lp maximizing z; abort$(site.modelStat <> 1) "no optimal solution";
File f /"%out%"/; put f; put z.l:0:8 /; putclose;
