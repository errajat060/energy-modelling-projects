$title Cheapest mix of electrolysis, pyrolysis and reforming under a CO2 limit (linear program)
$if not set out $set out out.txt
$if not set limit $set limit 8
$if not set grid $set grid 0.344
Set way /electro, pyro, reform/; Scalar pgas "kWh of gas per kg, pyrolysis"; pgas = 16.043/(4*1.008)*50.03/3.6/0.9;
Parameter cost(way) "EUR per kg", dirt(way) "kg of CO2 per kg";
cost('electro') = 54*0.080;               dirt('electro') = 54*%grid%;
cost('pyro') = 54/5*0.080 + pgas*0.035;   dirt('pyro') = 54/5*%grid%;
cost('reform') = 44.5*(0.035 + 0.0561*3.6*0.080); dirt('reform') = 44.5*0.0561*3.6;
Positive Variable make(way) "t per hour"; Free Variable z; Equations goal, need, clean;
goal..  z =e= sum(way, cost(way)*make(way))/3;
need..  sum(way, make(way)) =e= 3;
clean.. sum(way, dirt(way)*make(way)) =l= 3*%limit%;
make.up('electro') = 1; make.up('pyro') = 1;
Model mix /all/; Solve mix using lp minimizing z; abort$(mix.modelStat <> 1) "no optimal solution";
File f /"%out%"/; put f; put z.l:0:10 /; putclose;
