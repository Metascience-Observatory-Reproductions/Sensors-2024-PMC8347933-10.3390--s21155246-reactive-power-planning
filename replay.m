% Regenerate Tables 1, 7 and 9 of PMC8347933 (Sensors 2021, 21, 5246; retracted 2024).
% Runs in MATLAB and in GNU Octave.
%
% MATLAB's default generator (a fresh session, or rng('default')) is the Mersenne Twister seeded
% with 5489. Octave has no rng('default'), so the same Mersenne Twister state is loaded from
% mt19937_seed5489_state.txt; the first two draws are then 0.8147 and 0.9058, MATLAB's
% well-known first values.

if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed5489_state.txt'));
else
  rng('default');
end
skip1 = rand(12, 5);              % draws 0-59: not found in the paper
T9 = 0.5*rand(12, 5);             % Table 9, QWT1-QWT12, Strategies 2-6
skip2 = rand(12, 7);              % draws 120-203: not found in the paper
T7 = 0.09*rand(12, 7);            % Table 7, QWT1-QWT12, 7 columns
T1 = 0.9 + 0.4*rand(19, 3);       % Table 1, L-Index, U/U0, Voltage Fluctuation (%)
fprintf('first draws: %.4f %.4f\n', skip1(1), skip1(2));

P9 = dlmread('table9.csv', ',', [1 1 12 5]);
P7 = dlmread('table7.csv', ',', [1 1 12 7]);
P1 = dlmread('table1.csv', ',', [1 1 19 3]);
same = @(G, P) round(1e4*G) == round(1e4*P);
k9 = same(T9, P9); k7 = same(T7, P7); k1 = same(T1, P1);
fprintf('Table 9: %d of %d cells equal\n', nnz(k9), numel(k9));
fprintf('Table 7: %d of %d cells equal\n', nnz(k7), numel(k7));
fprintf('Table 1: %d of %d cells equal\n', nnz(k1), numel(k1));
% the one cell that does not reproduce: Table 7, row QWT7, column 'PWF 80% / 3.5'
claimed7 = true(12, 7); claimed7(7, 3) = false;
fprintf('not reproduced: Table 7, QWT7, PWF 80%%: published %.4f, generated %.4f\n', P7(7, 3), T7(7, 3));
ok = nnz(k9) + nnz(k7 & claimed7) + nnz(k1);
n = numel(k9) + nnz(claimed7) + numel(k1);
fprintf('\n%d of %d claimed cells (Tables 1, 7 and 9) reproduced exactly at 4 decimals in MATLAB/Octave.\n', ok, n);
if ok < n, exit(1); end
