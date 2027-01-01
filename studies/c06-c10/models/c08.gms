$title C08: two stacks, a tank and a test stand, two weeks (MIP)
Set t(*); Parameter p(t), use(t); Scalar cap;
$gdxin data/gams.gdx
$load t p use cap
Integer Variable n(t); Positive Variables s(t), v(t); Variable z; Equations obj, bal(t), st(t), last;
n.up(t) = 2; s.up(t) = cap;
obj..    z =e= sum(t, 1.25*p(t)*n(t) + 25*v(t));
bal(t).. s(t) =e= s(t-1) + floor(cap/2)$(ord(t) = 1) + n(t) - use(t);
st(t)..  v(t) =g= n(t) - n(t-1);
last..   sum(t$(ord(t) = card(t)), s(t)) =e= floor(cap/2);
Model m /all/; option optcr=0; Solve m using mip minimizing z;
file f /out.txt/; f.nd=6; f.nw=24; put f m.modelstat:4:0 z.l;
