% Calculates the studies C01 to C10 in MATLAB and saves the numbers, so that they can be compared with Python.
% Open this file in MATLAB and press Run. It takes a few seconds and needs no toolbox.
% It writes studies/c01-c05/data/matlab.json and studies/c06-c10/data/matlab.json.
matlab_checks_root = fileparts(fileparts(mfilename('fullpath')));
for matlab_checks_set = {'c01-c05', 'c06-c10'}
  fprintf('%s: ', matlab_checks_set{1});
  run(fullfile(matlab_checks_root, 'studies', matlab_checks_set{1}, 'models', 'checks.m'));
end
disp('Finished.')
