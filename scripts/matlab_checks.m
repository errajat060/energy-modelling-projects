% Calculates the studies C01 to C40 in MATLAB and saves the numbers, so that they can be compared with Python.
% Open this file in MATLAB and press Run. It takes a few seconds and needs no toolbox.
% It writes data/matlab.json in the folders studies/c01-c05, c06-c10, c11-c15, c16-c20, c21-c25, c26-c30, c31-c35 and c36-c40.
matlab_checks_root = fileparts(fileparts(mfilename('fullpath')));
for matlab_checks_set = {'c01-c05', 'c06-c10', 'c11-c15', 'c16-c20', 'c21-c25', 'c26-c30', 'c31-c35', 'c36-c40'}
  fprintf('%s: ', matlab_checks_set{1});
  run(fullfile(matlab_checks_root, 'studies', matlab_checks_set{1}, 'models', 'checks.m'));
end
disp('Finished.')
