$title Hydrogen by road or from an own plant until the pipeline comes (linear program)
* data.gms is written by check.py and holds meanPrice, the mean power price of 2025. Prices: Bundesnetzagentur, SMARD.de, CC BY 4.0.
* own is the share of the hydrogen that an own plant makes, so the model could also choose a mix.
$if not set out $set out out.txt
$if not set wait $set wait 8
Set y "years" /y1*y20/;
$include data.gms
Scalar rate, build, run; rate = log(1.07); build = 54/8760*2000; run = 54*meanPrice/1000 + 0.03*build;
Parameter worth(y) "EUR today for 1 EUR per year, paid during this year"; worth(y) = (exp(-rate*(ord(y) - 1)) - exp(-rate*ord(y)))/rate;
Positive Variables own, made(y), bought(y); Free Variable z;
Equations goal, use(y), size(y);
goal..    z =e= build*own + sum(y, worth(y)*(run*made(y) + (9$(ord(y) <= %wait%) + 5$(ord(y) > %wait%))*bought(y)));
use(y)..  made(y) + bought(y) =e= 1;
size(y).. made(y) =l= own;
Model plan /all/; Solve plan using lp minimizing z; abort$(plan.modelStat <> 1) "no optimal solution";
File f /"%out%"/; put f; put z.l:0:9 /; putclose;
