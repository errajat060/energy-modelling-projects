$title Heat for a town from cheap power, with a hot water store for 600 MWh: two weeks in February (linear program)
* data.gms is written by check.py and holds price and heat. Prices: Bundesnetzagentur, SMARD.de. Temperature: ERA5, Open-Meteo.com. Both CC BY 4.0.
$if not set out $set out out.txt
Set t "hours" /t001*t336/;
$include data.gms
Scalar gasHeat "EUR per MWh of heat from gas"; gasHeat = (35 + 56.1*3.6/1000*80)/0.92;
Positive Variables power(t), gas(t), into(t), taken(t), level(t); Free Variable z;
Equations goal, serve(t), store(t);
goal..     z =e= sum(t, price(t)*power(t) + gasHeat*gas(t));
serve(t).. 0.99*power(t) + gas(t) + taken(t) - into(t) =e= heat(t);
store(t).. level(t) =e= 0.999*level(t--1) + into(t) - taken(t);
power.up(t) = 120; into.up(t) = 50; taken.up(t) = 50; level.up(t) = 600;
Model town /all/; Solve town using lp minimizing z; abort$(town.modelStat <> 1) "no optimal solution";
File f /"%out%"/; put f; put z.l:0:8 /; putclose;
