$title C07: the small allocation test with example numbers (LP)
Positive Variables pem, pyr; Variable z; Equations obj, need;
obj.. z =e= 80*pem + 55*pyr;
need.. pem + pyr =g= 100;
pem.up = 54; pyr.up = 80;
Model m /all/; Solve m using lp minimizing z;
file f /out.txt/; f.nd=6; f.nw=24; put f m.modelstat:4:0 z.l;
