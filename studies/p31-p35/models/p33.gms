$title P33: largest hydrogen flow of a pipeline from 80 to 60 bar over 100 km (NLP, 100 segments)
Set n /n0*n100/, pt /new, used, rough/;
$if not set pipe $set pipe used
Parameter kk(pt) / new 0.01, used 0.05, rough 0.1 /;
Scalar D /0.98/, dx /1000/, RT, mol /2.016e-3/, B /14.3e-6/, mu /8.6e-6/, A, k; RT = 8.314462618*283.15; A = pi*sqr(D)/4; k = kk("%pipe%")*1e-3;
Variables p(n) bar, r(n) "density kg per m3", flow "kg/s", y "1/sqrt(friction)"; Equations den(n), seg(n), col;
den(n)..              r(n)*(1+sqrt(1+4*B*p(n)*1e5/RT)) =e= mol*2*p(n)*1e5/RT;
seg(n)$(ord(n)>1)..   (p(n-1)-p(n))*1e5*(r(n)+r(n-1))/2 =e= dx/(2*D)*sqr(flow/A)/sqr(y);
col..                 y =e= -2*log10(k/(3.71*D) + 2.51*y*pi*D*mu/(4*flow));
p.l(n) = 80 - 20*(ord(n)-1)/100; p.lo(n)=40; p.up(n)=90; p.fx("n0")=80; p.fx("n100")=60; r.l(n)=5; r.lo(n)=1; r.up(n)=10; flow.l=100; flow.lo=10; flow.up=500; y.l=9.5; y.lo=5; y.up=20;
Model pipe /all/; Solve pipe using nlp maximizing flow;
file f /out.txt/; f.nd=6; f.nw=24; put f pipe.modelstat:4:0 flow.l;
