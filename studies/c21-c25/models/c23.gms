$title C23: smallest store between a steady plant and a demand that changes with the season (LP)
Set d /d1*d365/; Parameter use(d) "use per day over the mean use"; use(d) = 1 + 0.4*cos(2*pi*(ord(d) - 1)/365);
Scalar make; make = sum(d, use(d))/card(d);
Positive Variables level(d), size; Variable z; Equations obj, bal(d), full(d);
obj..     z =e= size;
bal(d)..  level(d) =e= level(d--1) + make - use(d);
full(d).. level(d) =l= size;
Model m /all/; Solve m using lp minimizing z;
file f /out.txt/; f.nd=9; f.nw=24; put f m.modelstat:4:0 z.l;
