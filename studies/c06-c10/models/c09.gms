$title C09: feed and hydrogen for a biorefinery under a CO2 limit (LP)
$if not set pct $set pct 60
Set i /easy, middle, hard/; Parameter need(i) /easy 25, middle 31.5, hard 38/, extra(i) /easy 40, middle 15, hard 0/, share(i) /easy 0.3, middle 0.5, hard 1/;
Scalar ck; ck = 44.5*0.20196;
Positive Variables x(i), gas, green; Variable z; Equations obj, feed, h2, co2;
obj..  z =e= sum(i, extra(i)*x(i))/1000 + 44.5*0.035*gas + 5.5*green;
feed.. sum(i, x(i)) =e= 500;
h2..   gas + green =e= sum(i, need(i)*x(i))/1000;
co2..  ck*gas =l= 500*0.038*ck*%pct%/100;
x.up(i) = share(i)*500;
Model m /all/; Solve m using lp minimizing z;
file f /out.txt/; f.nd=9; f.nw=24; put f m.modelstat:4:0 z.l;
