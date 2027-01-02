$title At which pressure should the next compressor station stand? (nonlinear program)
* 1,900 km of pipeline, 80 bar after each station. The integral of the density over the pressure is used in closed form.
$if not set out $set out out.txt
$if not set mt $set mt 4
Scalar L "m" /1900e3/, D "m" /1.18/, k "m" /0.05e-3/, T "K" /288.15/, M "kg per mol" /2.016e-3/, B "m3 per mol" /14.5e-6/, mu "Pa s" /8.75e-6/, R /8.314462618/, g /1.41/, p1 "bar" /80/, eta /0.76/
       q "kg per s", A, Re, f "friction" /0.01/, ann, c;
q = %mt%*1e9/(8760*3600); A = pi*D*D/4; Re = 4*q/(pi*D*mu); ann = 0.06/(1 - 1.06**(-40)) + 0.01; c = 4*B*1e5/(R*T);
Set i /1*60/; loop(i, f = 1/sqr(2*log10(k/(3.71*D) + 2.51/(Re*sqrt(f)))));
$macro FI(x) (M/(2*B)*(2/(3*c)*(1 + c*(x))**1.5 - (x))*1e5)
$macro ZI(x) ((1 + sqrt(1 + c*(x)))/2)
Variable p "bar before the next station", n "stations", mw, cost; Equations stations, power, total;
stations.. n*(FI(p1) - FI(p))*2*D/(f*sqr(q/A)) =e= L;
power..    mw =e= n*q/M*g/(g - 1)*(ZI(p) + ZI(p1))/2*R*T*((p1/p)**((g - 1)/g) - 1)/eta/1e6;
total..    cost =e= (ann*(L/1000*(0.7*0.6 + 0.3*3.4) + 3.4*mw + 15*n)*1e6 + 100*mw*8760)/(q*3600*8760);
p.lo = 20; p.up = 79; p.l = 65; n.lo = 0.01; n.l = 10; mw.lo = 0; mw.l = 100;
Model pipe /all/; Solve pipe using nlp minimizing cost; abort$(pipe.modelStat > 2) "no optimal solution";
File o /"%out%"/; put o; put cost.l:0:12 /; putclose;
