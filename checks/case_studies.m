% The sums of the six case studies. Runs in MATLAB and Octave.
r = {'lingen', 300 / 5.6; ...
     'iron', 1000 * 3 * 2.016 / (2 * 55.845)};
r(end+1, :) = {'share', 100 * 9000 / (2e6 * r{2, 2} / 1000)};
r(end+1, :) = {'grid', 18900 / 9040};
r(end+1, :) = {'ammonia', 2600 * 3 * 1.008 / 17.031};
r(end+1, :) = {'cracker', 100 * 350 / r{5, 2}};
r(end+1, :) = {'tonnes', 250e6 * 0.0899 / 1000};
r(end+1, :) = {'hours', r{7, 2} * 53.2 / 160};
r(end+1, :) = {'daily', 500000 / 365};
for k = 1:size(r, 1)
  fprintf('%s %.6f\n', r{k, 1}, r{k, 2});
end
