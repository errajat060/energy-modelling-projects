$title C13: most wind power that a battery can move to a steady load, two weeks (LP)
$include data.gms
Scalar size; size = 4*load;
Positive Variables c(t), d(t), s(t); Variable z; Equations obj, bal(t);
obj..    z =e= sum(t, d(t));
bal(t).. s(t) =e= s(t-1) + 0.88*c(t) - d(t);
c.up(t) = min(size/4, max(0, wind(t) - load)); d.up(t) = min(size/4, max(0, load - wind(t))); s.up(t) = size;
Model m /all/; Solve m using lp maximizing z;
file f /out.txt/; f.nd=9; f.nw=24; put f m.modelstat:4:0 z.l;
