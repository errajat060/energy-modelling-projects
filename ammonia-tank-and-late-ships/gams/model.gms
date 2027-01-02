$title Smallest ammonia tank if every second ship is late, 84 days in steps of 6 hours (linear program)
$if not set out $set out out.txt
$if not set late $set late 7
Set q "steps of 6 hours" /q1*q336/; Scalar use "t per step"; use = 600000/365/4;
* ships of 30,000 t are planned every 18.25 days, which is 73 steps
Parameter ship(q); ship(q) = 30000$(mod(ord(q) - 1, 146) = 0) + 30000$(mod(ord(q) - 1, 146) = 73 + 4*%late%);
Positive Variables level(q), first, size; Free Variable z; Equations goal, stock(q), full(q);
goal..     z =e= size;
stock(q).. level(q) =e= level(q-1) + first$(ord(q) = 1) + ship(q) - use;
full(q)..  level(q) + use =l= size;
Model tank /all/; Solve tank using lp minimizing z; abort$(tank.modelStat <> 1) "no optimal solution";
File f /"%out%"/; put f; put z.l:0:8 /; putclose;
