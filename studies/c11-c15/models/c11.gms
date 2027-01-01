$title C11: electric boiler and electrolyzers share one grid connection, two weeks (LP)
$if not set h2 $set h2 4
$include data.gms
Scalar heat, gas; heat = 0.99/0.92*(35 + 0.20196*80); gas = %h2%*1000/54;
Positive Variables b(t), e(t); Variable z; Equations obj, grid(t);
obj..     z =e= sum(t, (heat - p(t) - 20)*b(t) + (gas - p(t) - 20)*e(t));
grid(t).. b(t) + e(t) =l= 100;
b.up(t) = 70; e.up(t) = 50;
Model m /all/; Solve m using lp maximizing z;
file f /out.txt/; f.nd=9; f.nw=24; put f m.modelstat:4:0 z.l;
