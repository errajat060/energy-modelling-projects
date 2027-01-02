$title Bookings or fee that empty the account of a hydrogen network by 2055 (linear program)
$if not set out $set out out.txt
$if not set full $set full 2040
$if not set gw $set gw 0
Set y /2025*2055/; Alias (y, v);
Parameter build(y) "million EUR", share(y) "bookings over all bookings"; build(y) = (19000/8)$(ord(y) <= 8); share(y) = min((ord(y) - 1)/(%full% - 2025), 1);
Variables paid(y), rest(y), level(y), z; Positive Variables power, fee; Equations pay(y), left(y), acc(y), goal;
* paid: paid off in the year, rest: value at its end. With gw = 0 the bookings are free and the fee is 25, otherwise the fee is free
pay(y)..  paid(y)*(card(y) - ord(y) + 1) =e= rest(y-1) + build(y);
left(y).. rest(y) =e= rest(y-1) + build(y) - paid(y);
acc(y)..  level(y) =e= 1.03*level(y-1) + 25*share(y)*power$(%gw% = 0) + %gw%*share(y)*fee$(%gw% > 0) - paid(y) - 0.05*(rest(y-1) + build(y)) - 0.015*sum(v$(ord(v) <= ord(y)), build(v));
goal..    z =e= power + fee;
level.lo('2055') = 0;
Model network /all/; Solve network using lp minimizing z; abort$(network.modelStat <> 1) "no optimal solution";
File f /"%out%"/; put f; put z.l:0:10 /; putclose;
