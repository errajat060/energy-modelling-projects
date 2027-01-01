$title P31: booking of entry capacity at the ramp-up tariff (LP)
Set i; Parameter price(i);
$gdxin data/gams.gdx
$load i=b price=pb
Scalar tariff / 26.11 /, conv, width / 10 /, target / 400000 /; conv = 39.41/53.6;
Positive Variables x(i), book; Variable cost; Equations obj, need, lim(i);
obj..    cost =e= sum(i, width*price(i)*x(i)) + tariff*1000*conv*book;
need..   sum(i, width*x(i)) =e= target;
lim(i).. x(i) =l= book;
book.up = 100;
Model m /all/; Solve m using lp minimizing cost;
file f /out.txt/; f.nd=6; f.nw=24; put f m.modelstat:4:0 cost.l book.l;
