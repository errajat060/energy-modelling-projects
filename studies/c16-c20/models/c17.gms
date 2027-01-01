$title C17: GW that must be booked so that one fee empties the account by 2055 (LP)
* The costs of every year are calculated here again from the investment.
Set y /2025*2055/; Alias (y, v);
$if not set full $set full 2040
$if not set gw $set gw 0
Scalar net /19000/, wacc /0.05/, loan /0.03/, care /0.015/, n; n = card(y);
Parameter add(y), share(y); add(y) = (net/8)$(ord(y) <= 8); share(y) = min((ord(y) - 1)/(%full% - 2025), 1);
Variables off(y), rest(y), level(y), z; Positive Variable g, fee; Equations pay(y), left(y), acc(y), goal;
* off: paid off in the year, rest: value at the end of the year, in million EUR
pay(y)..  off(y)*(n - ord(y) + 1) =e= rest(y-1) + add(y);
left(y).. rest(y) =e= rest(y-1) + add(y) - off(y);
acc(y)..  level(y) =e= (1 + loan)*level(y-1) + 25*share(y)*g$(%gw% = 0) + %gw%*share(y)*fee$(%gw% > 0)
                     - off(y) - wacc*(rest(y-1) + add(y)) - care*sum(v$(ord(v) <= ord(y)), add(v));
goal..    z =e= g + fee;
level.lo('2055') = 0;
Model m /all/; Solve m using lp minimizing z;
file f /out.txt/; f.nd=9; f.nw=24; put f m.modelstat:4:0 z.l;
