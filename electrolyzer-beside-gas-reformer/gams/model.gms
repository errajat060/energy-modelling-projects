$title An electrolyzer next to a slow gas reformer, two weeks in May (linear program)
* data.gms is written by check.py and holds the price. Prices: Bundesnetzagentur, SMARD.de, CC BY 4.0.
$if not set out $set out out.txt
Set t "hours" /t001*t336/;
$include data.gms
$if not set ramp $set ramp 0.05
Scalar route "EUR per t of hydrogen from natural gas"; route = 44.5*(35 + 56.1*3.6/1000*80);
Positive Variables electro(t), reformer(t); Free Variable z; Equations goal, need(t), up(t), down(t);
goal..                 z =e= route*3*card(t) - sum(t, 54*price(t)*electro(t) + route*reformer(t));
need(t)..              electro(t) + reformer(t) =e= 3;
up(t)$(ord(t) > 1)..   reformer(t) - reformer(t-1) =l= %ramp%*3;
down(t)$(ord(t) > 1).. reformer(t-1) - reformer(t) =l= %ramp%*3;
electro.up(t) = 1; reformer.up(t) = 3;
Model site /all/; Solve site using lp maximizing z; abort$(site.modelStat <> 1) "no optimal solution";
File f /"%out%"/; put f; put z.l:0:8 /; putclose;
