$title Green hydrogen by the month or by the hour: EUR for power in two weeks (linear program)
* 100 MW have to use 15,000 MWh. Either any hour counts, or only the hours in which a contract for 200 MW of wind gives enough.
* data.gms is written by check.py and holds prices and wind. Prices: Bundesnetzagentur, SMARD.de. Wind: ERA5, Open-Meteo.com. Both CC BY 4.0.
$if not set out $set out out.txt
Set t "hours" /t001*t336/;
$include data.gms
Positive Variable e(t) "MWh used"; Free Variable z; Equations goal, need; Parameter cost(*);
goal.. z =e= sum(t, price(t)*e(t));
need.. sum(t, e(t)) =e= 15000;
Model power /all/;
e.up(t) = 100;                     Solve power using lp minimizing z; abort$(power.modelStat <> 1) "no optimal solution"; cost('month') = z.l;
e.up(t) = min(100, 200*wind(t));   Solve power using lp minimizing z; abort$(power.modelStat <> 1) "no optimal solution"; cost('hour') = z.l;
File f /"%out%"/; put f; put cost('month'):0:8 / cost('hour'):0:8 /; putclose;
