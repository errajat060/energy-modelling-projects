$title C19: fewest homes that take all the hydrogen within the blending limit, two weeks in summer (LP)
$include data.gms
Positive Variables i(t), s(t), n; Variable z; Equations obj, lev(t), lim(t);
obj..    z =e= n;
lev(t).. s(t) =e= s(t-1) + made(t) - i(t);
lim(t).. i(t) =l= n*room(t);
s.up(t) = 550;
Model m /all/; Solve m using lp minimizing z;
file f /out.txt/; f.nd=9; f.nw=24; put f m.modelstat:4:0 z.l;
