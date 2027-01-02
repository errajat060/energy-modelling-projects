% Second calculation, written separately: bedtime.m puts the nodes on the edges of the cells and has its own time steps. No toolbox needed.
addpath(fileparts(mfilename('fullpath')));
v = [bedtime(1, 0.01, 2.4, 1000) bedtime(0, 0.01, 2.4, 1000) bedtime(1, 0.02, 19, 1000) bedtime(0, 0.02, 19, 1000) bedtime(1, 0.01, 2.4, 20) bedtime(0, 0.01, 2.4, 20)];
fprintf('%.10g ', v); fprintf('\n');
if ~exist('OCTAVE_VERSION', 'builtin')   % MATLAB saves the numbers, and check.py compares them
  id = fopen(fullfile(fileparts(fileparts(mfilename('fullpath'))), 'results', 'matlab.json'), 'w');
  fprintf(id, '{"version": "%s", "values": [%s]}\n', version, strjoin(arrayfun(@(x) sprintf('%.10g', x), v, 'UniformOutput', false), ', ')); fclose(id);
end
