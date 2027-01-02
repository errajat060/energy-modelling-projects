$title A plant with 30 MW that needs 200 full hours in two weeks, and its oxygen (linear program)
* data.gms is written by check.py and holds the price. Prices: Bundesnetzagentur, SMARD.de, CC BY 4.0.
$if not set out $set out out.txt
Set t "hours" /t001*t336/;
$include data.gms
Positive Variables power(t), oxygen(t); Free Variable z; Equations goal, need, split(t);
goal..     z =e= sum(t, price(t)*(power(t) - 0.25*oxygen(t)));
need..     sum(t, power(t)) =e= 200*30;
split(t).. oxygen(t) =e= power(t)/54*31.998/2/2.016;
power.up(t) = 30;
Model plant /all/; Solve plant using lp minimizing z; abort$(plant.modelStat <> 1) "no optimal solution";
File f /"%out%"/; put f; put z.l:0:8 /; putclose;
