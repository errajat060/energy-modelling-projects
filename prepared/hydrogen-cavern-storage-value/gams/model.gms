$title Hydrogen store for a steady customer: cheapest power in two weeks (linear program)
* data.gms is written by check.py and holds the prices. Two weeks fit into a small GAMS licence. Prices: Bundesnetzagentur, SMARD.de, CC BY 4.0.
$if not set out $set out out.txt
Set t "hours" /t001*t336/;
$include data.gms
Scalars kwh "kWh per kg" /54/, push "kWh per kg into the store" /1.5/, loss /0.01/, size "t" /500/, top "t per hour", need "t per hour"; top = 500/kwh; need = top/2;
Positive Variables made(t), into(t), taken(t), level(t); Free Variable z;
Equations goal, serve(t), store(t);
goal..     z =e= sum(t, (kwh*made(t) + push*into(t))*price(t) + 0.001*into(t));
serve(t).. made(t) - into(t) + taken(t) =e= need;
store(t).. level(t) =e= level(t-1) + (size/2)$(ord(t) = 1) + (1 - loss)*into(t) - taken(t);
made.up(t) = top; into.up(t) = top; taken.up(t) = need; level.up(t) = size; level.lo(t)$(ord(t) = card(t)) = size/2;
Model cavern /all/; Solve cavern using lp minimizing z; abort$(cavern.modelStat <> 1) "no optimal solution";
File f /"%out%"/; put f; put z.l:0:8 /; putclose;
