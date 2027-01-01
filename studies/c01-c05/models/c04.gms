$title C04: at which pressure should the next compressor stand (NLP)
$if not set mt $set mt 4
Scalar L /1900e3/, D /1.18/, k /0.05e-3/, T /288.15/, M /2.016e-3/, B /14.5e-6/, mu /8.75e-6/, R /8.314462618/, g /1.41/, p1 /80/, eta /0.76/
       q kg per s, A, Re, f friction / 0.01 /, ann, c;
q = %mt%*1e9/(8760*3600); A = pi*D*D/4; Re = 4*q/(pi*D*mu); ann = 0.06/(1 - 1.06**(-40)) + 0.01; c = 4*B*1e5/(R*T);
Set i /1*60/; loop(i, f = 1/sqr(2*log10(k/(3.71*D) + 2.51/(Re*sqrt(f)))));
* integral of the density over the pressure in closed form, pressure in bar; z = compressibility
$macro FI(x) (M/(2*B)*(2/(3*c)*(1 + c*(x))**1.5 - (x))*1e5)
$macro ZI(x) ((1 + sqrt(1 + c*(x)))/2)
Variable p, n, mw, cost; Equations stations, power, total;
stations.. n*(FI(p1) - FI(p))*2*D/(f*sqr(q/A)) =e= L;
power..    mw =e= n*q/M*g/(g-1)*(ZI(p) + ZI(p1))/2*R*T*((p1/p)**((g-1)/g) - 1)/eta/1e6;
total..    cost =e= (ann*(L/1000*(0.7*0.6 + 0.3*3.4) + 3.4*mw + 15*n)*1e6 + 100*mw*8760)/(q*3600*8760);
p.lo = 20; p.up = 79; p.l = 65; n.lo = 0.01; n.l = 10; mw.l = 100; mw.lo = 0;
Model m4 /all/; Solve m4 using nlp minimizing cost;
file o /out.txt/; o.nd=9; o.nw=24; put o m4.modelstat:4:0 cost.l p.l;
