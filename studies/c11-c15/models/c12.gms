$title C12: cheapest hours for a small electrolyzer with a store, two weeks (LP)
$include data.gms
Positive Variables x(t), s(t); Variable z; Equations obj, bal(t);
obj..    z =e= sum(t, p(t)*x(t))*57.1/1000;
bal(t).. s(t) =e= s(t-1) + 150$(ord(t) = 1) + x(t) - use(t);
x.up(t) = top; s.up(t) = 300; s.fx(t)$(ord(t) = card(t)) = 150;
Model m /all/; Solve m using lp minimizing z;
file f /out.txt/; f.nd=9; f.nw=24; put f m.modelstat:4:0 z.l;
