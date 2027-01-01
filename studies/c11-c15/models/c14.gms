$title C14: 500 MW of electrolyzers south or north of a full line, two weeks (LP)
$if not set south $set south 1
$include data.gms
Positive Variables flow(t), lost(t), es(t), en(t); Variable z; Equations obj, bal(t), north(t);
obj..      z =e= sum(t, lost(t));
bal(t)..   made(t) =l= need(t) + flow(t) + es(t) + lost(t);
north(t).. en(t) =l= flow(t);
flow.up(t) = 4000; es.up(t) = 500*%south%; en.up(t) = 500*(1 - %south%);
Model m /all/; Solve m using lp minimizing z;
file f /out.txt/; f.nd=9; f.nw=24; put f m.modelstat:4:0 z.l;
