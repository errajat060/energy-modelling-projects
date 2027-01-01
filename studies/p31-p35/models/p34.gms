$title P34: running plan with stack wear per hour and per start (LP)
Set t(*); Parameter price(t);
$gdxin data/gams.gdx
$load t=h price=ph
Scalar gain, wear / 6.25 /; gain = 4000/53.6;
Positive Variables u(t), v(t); Variable margin; Equations obj, st(t);
obj..   margin =e= 100*sum(t, (gain - price(t) - wear)*u(t) - 5*wear*v(t));
st(t).. v(t) =g= u(t) - u(t-1);
u.up(t)=1; v.up(t)=1;
Model m /all/; Solve m using lp maximizing margin;
file f /out.txt/; f.nd=6; f.nw=24; put f m.modelstat:4:0 margin.l;
