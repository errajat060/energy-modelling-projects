$title Store of a hydrogen station and the queue of trucks as a chain of states (linear programs)
* data.gms is written by check.py and holds part, the share of the trucks in every hour.
$if not set out $set out out.txt
$if not set c $set c 4
Set h "hours" /h1*h24/;
$include data.gms
Positive Variables stock(h), size; Free Variable kg; Equations goalStore, day(h), full(h);
goalStore.. kg =e= size;
day(h)..    stock(h) =e= stock(h--1) + 2000/24 - 2000*part(h);
full(h)..   stock(h) =l= size;
Model store /goalStore, day, full/; Solve store using lp minimizing kg; abort$(store.modelStat <> 1) "no optimal solution";
* 6 trucks per hour come, each dispenser fills 3 per hour. More than 80 trucks at the station practically never happen.
Set n "trucks at the station" /n0*n80/; Positive Variable chance(n); Free Variable queue; Equations goalQueue, flow(n), one;
goalQueue..                     queue =e= sum(n, max(ord(n) - 1 - %c%, 0)*chance(n))/6*60;
flow(n)$(ord(n) < card(n))..    6*chance(n) =e= 3*min(ord(n), %c%)*chance(n+1);
one..                           sum(n, chance(n)) =e= 1;
Model line /goalQueue, flow, one/; Solve line using lp minimizing queue; abort$(line.modelStat <> 1) "the queue has no solution";
File f /"%out%"/; put f; put queue.l:0:9 /; if(%c% = 4, put kg.l:0:8 /); putclose;
