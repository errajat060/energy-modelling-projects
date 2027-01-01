Set t /t1*t24/;
$if not set case $abort "pass --case=Pxx"
$include data/%case%.inc

Positive Variables x(t) "electrolyzer MW", s(t) "storage kg";
Variable cost;
Equations defcost, bal(t);
x.up(t) = cap;
s.up(t) = stmax;
* kwh per kg -> kg per MWh = 1000/kwh
defcost.. cost =e= sum(t, price(t)*x(t));
bal(t).. s(t) =e= (s0$(ord(t)=1) + s(t-1)$(ord(t)>1)) + x(t)*1000/kwh - off(t);
* end-of-day storage must be restored to the starting level
s.lo('t24') = s0;
Model disp /defcost, bal/;
Solve disp using LP minimizing cost;
file res /'logs/%case%_gams.txt'/;
put res; put 'cost ', cost.l:0:2 /;
