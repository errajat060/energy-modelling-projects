$title P32: hydrogen from power or from gas, with a store and a hydrogen power plant (LP)
Set t(*); Parameter price(t);
$gdxin data/gams.gdx
$load t=h price=ph
Scalar eta, gc; eta = 33.33/53.6; gc = (40 + 0.2016*80)/0.76;
Positive Variables x(t), g(t), u(t), s(t); Variable cost; Equations obj, bal(t);
Alias(t,tt); Set first(t), last(t); first(t) = ord(t)=1; last(t) = ord(t)=card(t);
obj..    cost =e= sum(t, price(t)*x(t) + gc*g(t) - price(t)*0.58*u(t));
bal(t).. s(t) =e= sum(tt$(ord(tt)=ord(t)-1 or (first(t) and last(tt))), s(tt)) + eta*x(t) + g(t) - u(t) - 100;
x.up(t)=200; g.up(t)=100; u.up(t)=50; s.up(t)=5000;
Model m /all/; Solve m using lp minimizing cost;
file f /out.txt/; f.nd=6; f.nw=24; put f m.modelstat:4:0 cost.l;
