% Second calculation. The queue comes from its balance equations with room for 150 trucks, the store from the running sum.
v = []; jobs = [6 3; 6 4; 6 5; 3 2];                    % trucks per hour, dispensers. Each dispenser fills 3 trucks per hour
for j = 1:4
  come = jobs(j, 1); c = jobs(j, 2); m = 150; A = zeros(m + 1);
  for i = 0:m-1, A(i+2, i+1) = come; A(i+1, i+2) = 3*min(i + 1, c); end
  A = A - diag(sum(A, 1)); A(end, :) = 1; p = A \ [zeros(m, 1); 1];
  v = [v max((0:m) - c, 0)*p/come*60];
end
shape = [ones(1, 6) 12*ones(1, 3) 2*ones(1, 7) 12*ones(1, 3) 2*ones(1, 3) 1 1]/100; level = [0 cumsum(2000/24 - 2000*shape)];
v = [v max(level) - min(level)];
fprintf('%.10g ', v); fprintf('\n');
if ~exist('OCTAVE_VERSION', 'builtin')   % MATLAB saves the numbers, and check.py compares them
  id = fopen(fullfile(fileparts(fileparts(mfilename('fullpath'))), 'results', 'matlab.json'), 'w');
  fprintf(id, '{"version": "%s", "values": [%s]}\n', version, strjoin(arrayfun(@(x) sprintf('%.10g', x), v, 'UniformOutput', false), ', ')); fclose(id);
end
