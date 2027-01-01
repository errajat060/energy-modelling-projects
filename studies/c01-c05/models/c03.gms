$title C03: when to sign ten-year hydrogen contracts for a direct reduction plant (MIP)
$if not set co2 $set co2 350
Set y /2029*2052/, s(y) years in which a contract can be signed /2029*2043/; Alias (y,z);
Scalar gas / 35 /, tpt MWh gas per t of iron, ef / 0.20196 /, h2t / 60 /, lot / 15 /; tpt = 10.5/3.6;
Parameter k(y), co2(y), h2(y), save(y), now(y);
k(y) = min(1, (ord(y) - 1)/14); co2(y) = 80 + (%co2% - 80)*k(y); h2(y) = 6 - 2.5*k(y); now(y) = 1.06**(1 - ord(y));
save(y) = lot*1e6/h2t*tpt*(gas + ef*co2(y))/1e6;
Set live(y,z) contract signed in z runs in y; live(y,z) = yes$(s(z) and ord(y) ge ord(z) and ord(y) lt ord(z) + 10);
Integer Variable x(y); Variable gain; Equations obj, cap(y);
obj..    gain =e= sum(live(y,s), now(y)*(save(y) - lot*h2(s))*x(s));
cap(y).. sum(live(y,s), x(s)) =l= 2.5*h2t/lot;
x.up(s) = 2;
Model m /all/; option optcr=0; Solve m using mip maximizing gain;
file f /out.txt/; f.nd=6; f.nw=24; put f m.modelstat:4:0 gain.l;
