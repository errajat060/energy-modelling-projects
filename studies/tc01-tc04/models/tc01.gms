* TC-01: lowest loss of hydrogen for at most 0.03 % impurity. Variables: pressure after venting and flushed pore volumes.
$if not set y $set y 0.5
$if not set p $set p 20
Scalar R /8.314462/, y /%y%/, p /%p%/, w, pd, pa, out, stay, stored, pore;
w = 95/7164; pd = exp(-30800/(R*293.15) + 108/R); pa = pd*exp(0.2); out = pa/p;
stay = 1 - out*(1-y)/(y*(1-out)); stored = 3582*w*0.9/2.01588e-3; pore = 0.5e5/(R*293.15);
Variable rec; Positive Variables pb, n, bad, gas;
Equations e1, e2, e3, e4;
e1.. bad =e= pore*pb*(1-out)*exp(-n);
e2.. gas =e= stored - pore*pb*n;
e3.. bad*(1-3e-4) =l= 3e-4*gas;
e4.. rec*(stored/stay + pore*p*out) =e= gas;
pb.lo = 1.2*pd; pb.up = p; n.up = 30; pb.l = 2*pd; n.l = 3; gas.l = stored; bad.l = 1; rec.l = 0.8;
Model m /all/; Solve m using nlp maximizing rec;
File f /out.txt/; put f; f.nd = 10; f.nw = 24; put m.modelstat:0:0 / rec.l / n.l /;
