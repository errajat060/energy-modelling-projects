* Syntax test only. The smallest sum of positive numbers is zero, so the result 0 proves nothing. The real check is dispatch.gms.
Sets t /t1*t12/, r /P26,P28,P29,P30/;
Positive Variables h2_mw(r,t);
Variables obj;
Equations defobj, lim(r,t);
defobj.. obj =e= sum((r,t), h2_mw(r,t));
lim(r,t).. h2_mw(r,t) =l= 50;
Model verify_h2 /all/;
Solve verify_h2 using LP minimizing obj;
