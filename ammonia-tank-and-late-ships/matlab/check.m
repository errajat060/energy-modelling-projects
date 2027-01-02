% Second calculation. It tries all 256 ways in which eight ships can be on time or late, and takes the worst. No toolbox needed.
use = 600000/365; v = [];
for ship = [30000 15000]
  for late = [0 3 7 14]
    reserve = 0; top = 0;
    for way = 0:255
      come = sort((0:7)*ship/use + late*(bitand(way, 2.^(0:7)) > 0));          % days on which the ships arrive
      reserve = max(reserve, max(come*use - (0:7)*ship));                     % t that must be there before the first ship
      top = max(top, max((1:8)*ship - come*use));                             % highest level after a ship, without the reserve
    end
    v = [v reserve + top];
  end
end
fprintf('%.10g ', v); fprintf('\n');
if ~exist('OCTAVE_VERSION', 'builtin')   % MATLAB saves the numbers, and check.py compares them
  id = fopen(fullfile(fileparts(fileparts(mfilename('fullpath'))), 'results', 'matlab.json'), 'w');
  fprintf(id, '{"version": "%s", "values": [%s]}\n', version, strjoin(arrayfun(@(x) sprintf('%.10g', x), v, 'UniformOutput', false), ', ')); fclose(id);
end
