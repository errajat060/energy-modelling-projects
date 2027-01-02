$title Largest hydrogen flow of a pipe from 80 to 60 bar over 100 km (nonlinear program, 100 segments)
* --pipe=new, used or rough sets the roughness of the wall: 0.01, 0.05 or 0.1 mm.
$if not set pipe $set pipe used
$if not set out $set out out.txt
Set n "points along the pipe" /n0*n100/, kind /new, used, rough/;
Parameter wall(kind) "mm" /new 0.01, used 0.05, rough 0.1/;
Scalars D "m" /0.98/, dx "m" /1000/, mol "kg per mol" /2.016e-3/, B "m3 per mol" /14.3e-6/, mu "Pa s" /8.6e-6/, RT, A, k;
RT = 8.314462618*283.15; A = pi*sqr(D)/4; k = wall("%pipe%")*1e-3;
Variables p(n) "bar", r(n) "kg per m3", flow "kg per s", y "1 / sqrt(friction)";
Equations gas(n) "real gas", drop(n) "loss of pressure in a segment", wallq "Colebrook and White";
gas(n)..               r(n)*(1 + sqrt(1 + 4*B*p(n)*1e5/RT)) =e= mol*2*p(n)*1e5/RT;
drop(n)$(ord(n) > 1).. (p(n-1) - p(n))*1e5*(r(n) + r(n-1))/2 =e= dx/(2*D)*sqr(flow/A)/sqr(y);
wallq..                y =e= -2*log10(k/(3.71*D) + 2.51*y*pi*D*mu/(4*flow));
p.lo(n) = 40; p.up(n) = 90; p.l(n) = 80 - 20*(ord(n) - 1)/100; p.fx("n0") = 80; p.fx("n100") = 60;
r.lo(n) = 1; r.up(n) = 10; r.l(n) = 5; flow.lo = 10; flow.up = 500; flow.l = 100; y.lo = 5; y.up = 20; y.l = 9.5;
Model pipe /all/; Solve pipe using nlp maximizing flow; abort$(pipe.modelStat > 2) "no solution";
File f /"%out%"/; put f; put flow.l:0:8 /; putclose;
