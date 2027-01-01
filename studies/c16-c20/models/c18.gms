$title C18: surplus wind power to the market, into steam or switched off, two weeks (LP)
$include data.gms
Positive Variables m1(t), h(t), c(t); Variable z; Equations obj, bal(t);
obj..    z =e= sum(t, p(t)*m1(t) + steam*h(t));
bal(t).. m1(t) + h(t) + c(t) =e= extra(t);
h.up(t) = boiler;
Model m /all/; Solve m using lp maximizing z;
file f /out.txt/; f.nd=9; f.nw=24; put f m.modelstat:4:0 z.l;
