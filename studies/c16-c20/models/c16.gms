$title C16: cheapest power for a steady customer with a hydrogen store, two weeks (LP)
$include data.gms
Scalar need /4.6296296296296298/, top /9.2592592592592595/, size /500/;
Positive Variables x(t), i(t), o(t), s(t); Variable z; Equations obj, bal(t), lev(t);
obj..    z =e= sum(t, (54*x(t) + 1.5*i(t))*p(t) + 0.001*i(t));
bal(t).. x(t) - i(t) + o(t) =e= need;
lev(t).. s(t) =e= s(t-1) + (size/2)$(ord(t) = 1) + 0.99*i(t) - o(t);
x.up(t) = top; i.up(t) = top; o.up(t) = need; s.up(t) = size; s.lo(t)$(ord(t) = card(t)) = size/2;
Model m /all/; Solve m using lp minimizing z;
file f /out.txt/; f.nd=9; f.nw=24; put f m.modelstat:4:0 z.l;
