$title C12: smallest electrolyzer in MW for a store, one week that repeats (LP)
$if not set store $set store 200
$include data.gms
Set w(t); w(t) = ord(t) > 120 and ord(t) <= 288;
Positive Variables s(t), x(t), r; Variable z; Equations obj, bal(t), cap(t);
obj..       z =e= r*57.1/1000;
bal(t)$w(t).. s(t) =e= s(t-1)$w(t-1) + sum(tt$(ord(t) = 121 and ord(tt) = 288), s(tt)) + x(t) - use(t);
cap(t)$w(t).. x(t) =l= r;
s.up(t) = %store%;
Model m /all/; Solve m using lp minimizing z;
file f /out.txt/; f.nd=9; f.nw=24; put f m.modelstat:4:0 z.l;
