$title C20: gas turbine with starts and smallest load, two weeks (MIP)
$include data.gms
Binary Variable u(t); Positive Variables w(t), l(t); Variable z; Equations obj, st(t), lo1(t), up1(t);
* u: running, w: start, l: load from 0 to 1; fuel = 800/0.626*(u/9 + 8/9*l)
obj..    z =e= sum(t, 800*l(t)*(p(t) - 3) - cost*800/0.626*(u(t)/9 + 8/9*l(t)) - 60*800*w(t));
st(t)..  w(t) =g= u(t) - u(t-1);
lo1(t).. l(t) =g= 0.3*u(t);
up1(t).. l(t) =l= u(t);
Option optcr = 0, optca = 0;
Model m /all/; Solve m using mip maximizing z;
file f /out.txt/; f.nd=9; f.nw=24; put f m.modelstat:4:0 z.l;
