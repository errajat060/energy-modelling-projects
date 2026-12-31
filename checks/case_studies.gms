* The sums of the six case studies, solved as a linear system. Run: gams case_studies.gms
$offListing
Set c / lingen "kWh per kg", iron "kg H2 per t iron", share "% of 2 million t", grid "million EUR per km", ammonia "1000 t H2 inside", cracker "% that arrives", tonnes "t per year", hours "full load hours", daily "kg per day" /;
Variables x(c), z;
Equations lingen, iron, share, grid, ammonia, cracker, tonnes, hours, daily, goal;
lingen..  5.6*x('lingen') =e= 300;
iron..    2*55.845*x('iron') =e= 1000*3*2.016;
share..   2e6*x('iron')/1000*x('share')/100 =e= 9000;
grid..    9040*x('grid') =e= 18900;
ammonia.. 17.031*x('ammonia') =e= 2600*3*1.008;
cracker.. x('ammonia')*x('cracker')/100 =e= 350;
tonnes..  1000*x('tonnes') =e= 250e6*0.0899;
hours..   160*x('hours') =e= x('tonnes')*53.2;
daily..   365*x('daily') =e= 500000;
goal..    z =e= 0;
x.l(c) = 1;
Model sums / all /;
Solve sums using nlp minimizing z;
File out / case_studies_gams.txt /; put out;
loop(c, put c.tl:0, ' ', x.l(c):0:6 /);
putclose;
