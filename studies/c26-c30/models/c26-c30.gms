$title C26 to C30 calculated a second time in GAMS (linear programs)
* Independent academic models. No affiliation or endorsement.
* Power prices: Bundesnetzagentur, SMARD.de. Weather: ERA5, Open-Meteo.com. Both CC BY 4.0.
* The hourly models cover two weeks, so that they fit into a small licence. Assumed values are listed in models.py.
* data.gms is written by check.py.
$if not set out $set out out.txt
$include data.gms

Scalar eff "share that the battery gives back" /0.9/;

* C26: smallest backup plant for a steady need of 100 MW in the two weeks with the least wind and sun
Positive Variables in26(t), out26(t), level26(t), backup;
Free Variable z26;
Equations goal26, need26(t), store26(t);
goal26..     z26 =e= backup;
need26(t)..  supply26(t) + backup + out26(t) - in26(t) =g= 100;
store26(t).. level26(t) =e= level26(t--1) + eff*in26(t) - out26(t);
in26.up(t) = 100;  out26.up(t) = 100;  level26.up(t) = 400;
Model m26 /goal26, need26, store26/;
Solve m26 using lp minimizing z26;
abort$(m26.modelStat <> 1) "C26 has no optimal solution";

* C27: heat for a town from power or gas, with a store for 600 MWh
Scalar gasHeat "EUR per MWh of heat from gas";
gasHeat = (35 + 56.1*3.6/1000*80)/0.92;
Positive Variables power(t), gas(t), in27(t), out27(t), level27(t);
Free Variable z27;
Equations goal27, heat27(t), store27(t);
goal27..     z27 =e= sum(t, price27(t)*power(t) + gasHeat*gas(t));
heat27(t)..  0.99*power(t) + gas(t) + out27(t) - in27(t) =e= need27(t);
store27(t).. level27(t) =e= 0.999*level27(t--1) + in27(t) - out27(t);
power.up(t) = 120;  in27.up(t) = 50;  out27.up(t) = 50;  level27.up(t) = 600;
Model m27 /goal27, heat27, store27/;
Solve m27 using lp minimizing z27;
abort$(m27.modelStat <> 1) "C27 has no optimal solution";

* C28: eight years of waiting for a pipeline. own is the share of the hydrogen that an own plant makes
Set y "years" /y1*y20/;
Scalar rate, build, run;
rate = log(1.07);
build = 1e6*54/8760*2000/1e6;
run = 54*meanPrice/1000 + 0.03*build;
Parameter worth(y) "EUR today for 1 EUR per year, paid during this year";
worth(y) = (exp(-rate*(ord(y) - 1)) - exp(-rate*ord(y)))/rate;
Positive Variables own, made(y), bought(y);
Free Variable z28;
Equations goal28, use28(y), size28(y);
goal28..    z28 =e= build*own + sum(y, worth(y)*(run*made(y) + (9$(ord(y) <= 8) + 5$(ord(y) > 8))*bought(y)));
use28(y)..  made(y) + bought(y) =e= 1;
size28(y).. made(y) =l= own;
Model m28 /goal28, use28, size28/;
Solve m28 using lp minimizing z28;
abort$(m28.modelStat <> 1) "C28 has no optimal solution";

* C29: most power that leaves the park through a connection of 1,000 MW, with a battery of 400 MW and 1,600 MWh
Positive Variables sent(t), in29(t), out29(t), level29(t);
Free Variable z29;
Equations goal29, split29(t), store29(t);
goal29..     z29 =e= sum(t, sent(t));
split29(t).. sent(t) + in29(t) - out29(t) =l= supply29(t);
store29(t).. level29(t) =e= level29(t-1) + eff*in29(t) - out29(t);
sent.up(t) = 1000;  in29.up(t) = 400;  out29.up(t) = 400;  level29.up(t) = 1600;
Model m29 /goal29, split29, store29/;
Solve m29 using lp maximizing z29;
abort$(m29.modelStat <> 1) "C29 has no optimal solution";

* C30: smallest equal payment from 2026 to 2038 that pays for the work from 2039 to 2068
Set j /2026*2068/;
Scalar back /0.01/;
Positive Variables fund(j), pay;
Free Variable z30;
Equations goal30, year30(j);
goal30..    z30 =e= pay;
year30(j).. fund(j) =e= (1 + back)*fund(j-1) + pay$(ord(j) <= 13) - (1000/30)$(ord(j) > 13);
Model m30 /goal30, year30/;
Solve m30 using lp minimizing z30;
abort$(m30.modelStat <> 1) "C30 has no optimal solution";
Scalar pay1;
pay1 = z30.l;
back = 0.03;
Solve m30 using lp minimizing z30;
abort$(m30.modelStat <> 1) "C30 has no optimal solution";

File f /"%out%"/;
put f;
put z26.l:0:8 / z27.l:0:6 / z28.l:0:8 / own.l:0:6 / z29.l:0:6 / pay1:0:8 / z30.l:0:8 /;
putclose;
