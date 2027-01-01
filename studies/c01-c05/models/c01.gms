$title C01: smallest hydrogen store for a steady customer, two weeks of wind (LP)
Set t(*); Parameter w(t) largest production in t per hour;
$gdxin data/gams.gdx
$load t w
Scalar demand t per hour / 2 /;
Positive Variables make(t), level(t); Variable size; Equations bal(t), cap(t);
bal(t)..  level(t) =e= level(t--1) + make(t) - demand;
cap(t)..  level(t) =l= size;
make.up(t) = w(t);
Model m /all/; Solve m using lp minimizing size;
file f /out.txt/; f.nd=6; f.nw=24; put f m.modelstat:4:0 size.l;
