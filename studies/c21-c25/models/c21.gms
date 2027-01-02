$title C21: an electrolyzer next to a slow reformer, two weeks in May 2025 (LP)
$if not set ramp $set ramp 0.05
$include data.gms
Scalar smr "EUR per t of hydrogen from natural gas"; smr = 44.5*(35 + 56.1*3.6/1000*80);
Positive Variables el(t), ref(t); Variable z; Equations obj, bal(t), up(t), down(t);
obj..                  z =e= sum(t, 54*p(t)*el(t) + smr*ref(t)) - smr*3*card(t);
bal(t)..               el(t) + ref(t) =e= 3;
up(t)$(ord(t) > 1)..   ref(t) - ref(t-1) =l= %ramp%*3;
down(t)$(ord(t) > 1).. ref(t-1) - ref(t) =l= %ramp%*3;
el.up(t) = 1; ref.up(t) = 3;
Model m /all/; Solve m using lp minimizing z;
Scalar saved; saved = -z.l;
file f /out.txt/; f.nd=9; f.nw=24; put f m.modelstat:4:0 saved;
