$title C07: cheapest mix of electrolysis, pyrolysis and reforming under a CO2 limit (LP)
$if not set lim $set lim 5
Set r /el, py, sr/; Scalar kwh / 54 /, pgas; pgas = 16.043/(4*1.008)*50.03/3.6/0.9;
Parameter c(r), e(r); c('el') = kwh*0.08; c('py') = kwh/5*0.08 + pgas*0.035; c('sr') = 44.5*(0.035 + 0.20196*0.08);
e('el') = kwh*0.05; e('py') = kwh/5*0.05; e('sr') = 44.5*0.20196;
Positive Variable x(r); Variable z; Equations obj, need, co2;
obj..  z =e= sum(r, c(r)*x(r))/3;
need.. sum(r, x(r)) =e= 3;
co2..  sum(r, e(r)*x(r)) =l= 3*%lim%;
x.up('el') = 1; x.up('py') = 1;
Model m /all/; Solve m using lp minimizing z;
file f /out.txt/; f.nd=9; f.nw=24; put f m.modelstat:4:0 z.l;
