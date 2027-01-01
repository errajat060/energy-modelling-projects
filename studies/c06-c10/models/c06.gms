$title C06: when to run a heat and power plant, two weeks (MIP)
Set t(*); Parameter p(t);
$gdxin data/gams.gdx
$load t p
Scalar sw power price at which the plant equals the boiler; sw = (35 + 0.20196*80)*((22 + 59)/0.91 - 59/0.92)/22;
Binary Variable u(t); Positive Variables l(t), v(t); Variable gain; Equations obj, hi(t), lo(t), st(t);
obj..   gain =e= sum(t, 22*(p(t) - sw)*l(t) - 5000*v(t));
hi(t).. l(t) =l= u(t);
lo(t).. l(t) =g= 0.5*u(t);
st(t).. v(t) =g= u(t) - u(t-1);
Model m /all/; option optcr=0; Solve m using mip maximizing gain;
file f /out.txt/; f.nd=6; f.nw=24; put f m.modelstat:4:0 gain.l;
