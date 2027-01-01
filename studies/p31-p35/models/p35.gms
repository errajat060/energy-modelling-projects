$title P35: steady offtake of 1 t/h with a 24 hour buffer (LP)
Set t(*); Parameter price(t);
$gdxin data/gams.gdx
$load t=h price=ph
Positive Variables x(t), s(t); Variable cost; Equations obj, bal(t);
Alias(t,tt); Set first(t), last(t); first(t) = ord(t)=1; last(t) = ord(t)=card(t);
obj..    cost =e= sum(t, price(t)*x(t));
bal(t).. s(t) =e= sum(tt$(ord(tt)=ord(t)-1 or (first(t) and last(tt))), s(tt)) + x(t)/53.6 - 1;
x.up(t)=1.5*53.6; s.up(t)=24;
Model m /all/; Solve m using lp minimizing cost;
file f /out.txt/; f.nd=6; f.nw=24; put f m.modelstat:4:0 cost.l;
