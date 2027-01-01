$title C15: best solar field for electrolyzers, every 26th hour of the year (LP)
$include data.gms
* one kg per hour of the sample is made on average, the plants are sized for the lowest yearly costs
Scalar a; a = 0.07/(1 - 1.07**(-20));
Positive Variables e, v, x(t); Variable z; Equations obj, need, cap(t), sky(t);
obj..    z =e= (2000000*(a + 0.03)*e + 700000*(a + 0.015)*v)*0.054/8760;
need..   sum(t, x(t)) =e= card(t);
cap(t).. x(t) =l= e;
sky(t).. x(t) =l= pv(t)*v;
Model m /all/; Solve m using lp minimizing z;
file f /out.txt/; f.nd=9; f.nw=24; put f m.modelstat:4:0 z.l;
