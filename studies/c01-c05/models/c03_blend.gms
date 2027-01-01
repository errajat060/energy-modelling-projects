$title C03: the small blending test with example numbers (LP)
Positive Variables gas, h2; Variable cost; Equations obj, heat, co2;
obj..  cost =e= 45*gas + 95*h2;
heat.. gas + h2 =g= 100;
co2..  0.2*gas =l= 12;
gas.up = 100; h2.up = 100;
Model m /all/; Solve m using lp minimizing cost;
file f /out.txt/; f.nd=6; f.nw=24; put f m.modelstat:4:0 cost.l;
