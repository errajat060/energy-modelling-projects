$title What a reserve for the grid costs an electrolyzer: two weeks (linear program)
* In every block of four hours, 1 MW promises to use less (then it must run) or to use more (then it must stand still).
* data.gms is written by check.py and holds the prices. Two weeks fit into a small GAMS licence. Prices: Bundesnetzagentur, SMARD.de, CC BY 4.0.
$if not set out $set out out.txt
Sets t "hours" /t001*t336/, b "blocks of four hours" /b01*b84/, in(b,t); in(b,t) = yes$(ceil(ord(t)/4) = ord(b));
$include data.gms
Scalar worth "EUR per MWh of power at which hydrogen pays nothing"; worth = 5*1000/54;
Positive Variables less(b), more(b), y(t) "MW in use"; Free Variable z;
Equations goal, one(b), must(b,t), may(b,t);
goal..              z =e= sum(t, (worth - price(t))*y(t));
one(b)..            less(b) + more(b) =e= 1;
must(b,t)$in(b,t).. y(t) =g= less(b);
may(b,t)$in(b,t)..  y(t) =l= 1 - more(b);
Model reserve /all/; Solve reserve using lp maximizing z; abort$(reserve.modelStat <> 1) "no optimal solution";
Scalar lost "EUR against a plant without a promise"; lost = sum(t, max(worth - price(t), 0)) - z.l;
File f /"%out%"/; put f; put lost:0:8 /; putclose;
