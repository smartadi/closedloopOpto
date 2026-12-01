% fig1_jn_latency_dump.m -- write the Fig 1C loop latencies to CSV for fig1_jn_panels.py (2026-12-01).
% Runs latencyAnalysis.m up to the line that makes latency_ms (test 2026-04-23/1, lab server read only)
% and writes the vector; it saves no figure. Last run: n = 175, mean 29.03 ms, median 29.00, range 14.0-47.0.
%   matlab -batch "run('paper-writing/fig1_jn_latency_dump.m')"   (from the brain_paper root)
cd(fileparts(fileparts(mfilename('fullpath'))));   % brain_paper root (run() moves into paper-writing/)
L = readlines('latencyAnalysis.m');
k = find(strtrim(L) == "latency_ms = latency * 1000;", 1);
assert(~isempty(k), 'latencyAnalysis.m no longer has the latency_ms line; check before dumping');
eval(strjoin(L(1:k), newline));
out = fullfile('paper', 'figures_final', 'jn', 'fig1', 'latency_ms_test_2026-04-23_1.csv');
writematrix(latency_ms(:), out);
fprintf('[DUMP] n = %d, mean %.2f ms, median %.2f ms, range %.1f-%.1f ms -> %s\n', ...
    numel(latency_ms), mean(latency_ms), median(latency_ms), min(latency_ms), max(latency_ms), out);
