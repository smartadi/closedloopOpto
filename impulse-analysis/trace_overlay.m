% impulse-analysis -- extracted from Impulse_mouseDataAnalysis_all.m
% Run from impulse-analysis/ directory.
% Requires: load_experiments.m has been run first (allExperiments, selExp, t_win).

%% Single-session trace overlay â€” session 3
close all;
% TO_EXP: which allExperiments entry to draw (default 3 = AL_0033 2025-01-29 e1, Mouse 1b).
% Anna F2.4 (2026-10-29): A and C should show the same session. Aditya chose Mouse 1b for both
% (2026-10-30): ten graded amplitudes; 5b (entry 2, the old default) has two near-equal ones.
if ~exist('TO_EXP','var') || isempty(TO_EXP), TO_EXP = 3; end
imp3  = allExperiments(TO_EXP).imp;
uAmp3 = allExperiments(TO_EXP).uAmp;
mn3   = allExperiments(TO_EXP).mn;
td3   = allExperiments(TO_EXP).td;
en3   = allExperiments(TO_EXP).en;

PS = paperStyle();
setPaperDefaults();
figS = paperFig(PS.f2w, PS.f2h);   % 2A -- Fig-2 grid (see paperStyle f2w/f2h)
hold on;

% Model-fit window drawn LATER (after ylim is known) so it can span the full
% height; tShade = exact xlim of tf_fit.m paper figure (preWin_A=0.2 s, tFit_s=0.5 s).
% Update these values if tFit_s or preWin_A change in tf_fit.m.
tShade = [-0.2, 0.5];

% TALK VARIANT (2026-08-19, user: "i specifically want the first imp response figure to be
% drawn without the model fit window shown"). The fit window is a Methods detail -- in a talk
% it invites a question about the fit before the audience has been told there is a fit. Both
% knobs default to the paper behaviour, so nothing changes unless they are set in the base
% workspace before running.
% TO_FITWIN: 'bracket' (default since 2026-11-30, Nick's review: "the model fit window can just be a
% bracket") = a bracket under the traces with its label; true or 'band' = the old full-height grey band;
% false = no window at all (talk variant).
if ~exist('TO_FITWIN','var'), TO_FITWIN = 'bracket'; end
if ~exist('TO_OUTDIR','var'), TO_OUTDIR = '';   end   % non-empty = export here, not figure2/
% TO_BAND: 'sem' (default since 2026-11-30) or 'sd' (the old band, on the lowest and highest amplitude).
% Math approved by Aditya 2026-11-30: "lets do shadin only on the highest amp, remove the modelfit window
% add a bracket at bottom of figre, make sure eror bars are mean +- sem" (method block in chat, answering
% Nick's 11-03 comment on Fig 2A). Band = mean(t) +/- SD(t)/sqrt(n_a), n_a = trials at that amplitude.
if ~exist('TO_BAND','var'), TO_BAND = 'sem'; end
fitwin_band    = isequal(TO_FITWIN, true) || strcmp(string(TO_FITWIN), "band");
fitwin_bracket = strcmp(string(TO_FITWIN), "bracket");

% Pass 1: error band, drawn first so the mean traces sit on top. Faint fill only, no outline.
%   'sem': +/-1 SEM across trials, on the lowest and highest drawn amplitude (Aditya 2026-11-30: "traces are
%          getting too populating", top only; then "add shading to lowest amp as well"). The SEM is the
%          uncertainty of the mean trace the panel shows.
%   'sd' : +/-1 SD across trials on the lowest and highest drawn amplitude (the panel until 2026-11-30).
tw = t_win(:).';
drawIdx  = find(arrayfun(@(i) mod(i,2)==1 && ~isempty(imp3.dfImp{i}), 1:length(uAmp3)));
switch TO_BAND
    case 'sem', shadeIdx = unique([drawIdx(1) drawIdx(end)]);  band_alpha = 0.20;
    case 'sd',  shadeIdx = unique([drawIdx(1) drawIdx(end)]);  band_alpha = 0.08;
    otherwise, error('trace_overlay: TO_BAND must be ''sem'' or ''sd''');
end
for i = shadeIdx
    Y_i  = imp3.dfImp{i};                       % trials x time
    n_i  = size(Y_i, 1);
    mu_i = mean(Y_i, 1);
    sd_i = std(Y_i, 0, 1);                      % SD across trials (n-1)
    if strcmp(TO_BAND, 'sem'), e_i = sd_i / sqrt(n_i); else, e_i = sd_i; end
    fprintf('[trace_overlay] %s band: %.2f mW, n = %d trials, max half-width %.3f %%dF/F\n', ...
        upper(TO_BAND), uAmp3(i)/3, n_i, max(e_i));
    g_i = min(1-0.1*i, 0.78);                   % cap lightest (0 mW) so its swatch shows on white
    col_i = [g_i g_i g_i];
    a_i = band_alpha;
    if strcmp(TO_BAND, 'sem'), a_i = min(1, 0.15 / (1 - g_i)); end   % same light grey (0.85) for both bands:
    % at a fixed alpha the 0 mW band (grey 0.78) printed almost white
    fill([tw fliplr(tw)], [mu_i+e_i fliplr(mu_i-e_i)], col_i, ...
        'FaceAlpha', a_i, 'EdgeColor', 'none', 'HandleVisibility', 'off');
end
for i = drawIdx, fprintf('[trace_overlay] %.2f mW: n = %d trials\n', uAmp3(i)/3, size(imp3.dfImp{i}, 1)); end

% Pass 2: trial-mean traces
for i = 1:length(uAmp3)
    if mod(i,2)==1 && ~isempty(imp3.dfImp{i})
        g_i = min(1-0.1*i, 0.78);               % cap lightest (0 mW) so its swatch shows on white
        plot(t_win, mean(imp3.dfImp{i}, 1), ...
            'Color',[g_i g_i g_i],'LineWidth',2, ...
            'DisplayName', sprintf('%.2f mW', uAmp3(i)/3));
    end
end
xlim([-1,1]);
lgd = legend('Box','off','Location','southwest');
paperLegend(lgd);
paperAxes(gca,'XLength',0.25,'YLength',1,'XLabel','250 ms','YLabel','1% dF/F');
% Park the legend at the extreme bottom-left of the CANVAS (user 2026-09-30): the
% traces run through the 'southeast' slot. This MUST come after paperAxes -- that
% call resizes the axes, and an auto-located legend is re-laid-out when it does,
% which silently undoes any Position set beforehand. Location='none' pins it.
% Mouse 1b draws five amplitudes, and a five-row key there sits on the scale bars, so it parks
% in the bottom-right corner instead, below the rebound (2026-10-30).
drawnow; lgd.Units = 'normalized'; lgp = lgd.Position;
lgd.Location = 'none';
lgd.Position = [1 - lgp(3) - 0.01, 0.075, lgp(3), lgp(4)];

% Freeze the data-driven y-range, then draw the model-fit window spanning it
% full height and send it to the back (behind traces and SD fills).
yl_s = ylim(gca);  ylim(yl_s);
span = yl_s(2) - yl_s(1);
if fitwin_band
    hModelWin = patch([tShade(1) tShade(2) tShade(2) tShade(1)], ...
        [yl_s(1) yl_s(1) yl_s(2) yl_s(2)], [0.8 0.8 0.8], ...
        'FaceAlpha', 0.5, 'EdgeColor', 'none', 'HandleVisibility', 'off');
    uistack(hModelWin, 'bottom');
end

% Stimulation: a laser-command row along the top with its one pulse at t = 0 (Anna F2.2,
% 2026-10-29: "why a dot for the laser"). A dot reads as a data point; a pulse on a baseline reads
% as the input. Width = one imaging frame (Methods: single pulse 23-28 ms), so at this x-range it
% draws as a spike, which is what an impulse is.
pulse_w = 0.025;
lz_y = yl_s(1) + 0.86*span;  lz_h = 0.09*span;
plot([-1 0 0 pulse_w pulse_w 1], lz_y + [0 0 lz_h lz_h 0 0], 'Color', 'r', ...
    'LineWidth', 0.75, 'HandleVisibility', 'off', 'Clipping', 'off');
text(-0.97, lz_y + 0.02*span, 'Laser', 'Color','r','FontSize',PS.fs,'FontWeight','bold', ...
    'HorizontalAlignment','left','VerticalAlignment','bottom','Clipping','off');
% Model-fit window label at full text size (user 2026-10-30: "make sure the text model fit window
% is bigger"; it was 3.5 pt). At 6 pt it is wider than the band, so it sits just above the plot
% box, centred on the band, where nothing else is drawn.
if fitwin_band
    text(mean(tShade), yl_s(2), 'Model fit window', ...
        'FontSize', PS.fs, 'Color', [0.45 0.45 0.45], 'FontWeight', 'bold', ...
        'HorizontalAlignment', 'center', 'VerticalAlignment', 'bottom', 'Clipping', 'off');
end
% Bracket under the traces for the model-fit window (2026-11-30): end ticks point up at the traces, label
% below. Tagged so fig2_jn_panels.m can find and place it.
if fitwin_bracket
    yb = yl_s(1) - 0.04*span;  tk = 0.05*span;
    plot([tShade(1) tShade(1) tShade(2) tShade(2)], yb + [tk 0 0 tk], '-', 'Color', [0.3 0.3 0.3], ...
        'LineWidth', 0.5, 'HandleVisibility', 'off', 'Clipping', 'off', 'Tag', 'fitwin_bracket');
    text(mean(tShade), yb - 0.02*span, 'Model fit window', 'FontSize', PS.fs, 'Color', [0.3 0.3 0.3], ...
        'FontWeight', 'bold', 'HorizontalAlignment', 'center', 'VerticalAlignment', 'top', ...
        'Clipping', 'off', 'Tag', 'fitwin_label');
end

% TALK LEGEND (2026-08-19, user: "needs the legend shifted farther to bottom right to not
% overlap the traces, maybe make the text smaller"). The amplitude key is 5 rows deep, and at
% paper size 'southeast' still lands it on the rebound. Pushed into the bottom-right corner
% and shrunk -- on a slide the amplitudes are read off the ramp, not the numbers.
if isequal(TO_FITWIN, false)
    lgd.FontSize = max(3.5, PS.fs * 0.75);
    lgd.Units = 'normalized';
    pos = lgd.Position;
    lgd.Position = [1 - pos(3) - 0.005, 0.005, pos(3), pos(4)];
end

outDirS = fullfile(paperRoot, 'images', 'figure2');
if ~isempty(TO_OUTDIR), outDirS = TO_OUTDIR; end
jnAxesAll(figS);   % rule-book font/axis pass (see utils/jnAxesAll.m)
paperExport(figS, fullfile(outDirS, sprintf('imp_single_%s_%s_en%d.pdf',mn3,td3,en3)));


%%