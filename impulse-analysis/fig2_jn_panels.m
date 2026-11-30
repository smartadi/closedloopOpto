function fig2_jn_panels()
% FIG2_JN_PANELS  Lay out the seven JN Fig 2 panels from the .fig files of fig2_jn_capture.m.
%
% JN draft only (Aditya, 2026-11-03). Restyles what the producers drew: canvas, plot box, type sizes,
% legend positions and wording. No data value is touched, and panel letters and content stay the same
% so the vetted caption still holds. Output: paper/figures_final/jn/fig2/*.pdf, exact-size canvases, so
% plot boxes line up across a row when the assembly places them. Fonts per FIGURE_RULEBOOK: 7 pt bold
% labels and titles, 6 pt ticks and annotation. Panel letters are added at assembly.
root = fileparts(fileparts(mfilename('fullpath')));
addpath(genpath(fullfile(root,'utils')));
src = fullfile(root,'paper','figures_final','jn','fig2','src');
out = fullfile(root,'paper','figures_final','jn','fig2');
global PAPER_LABSTYLE                          %#ok<GVMIS> lab-style comparison run (sls_style_fig), 2026-11-05
if ~isempty(PAPER_LABSTYLE) && PAPER_LABSTYLE
    out = fullfile(root,'paper','figures_labstyle','jn','fig2');
    if ~exist(out,'dir'), mkdir(out); end
end
% SfN poster box 2 (2026-11-10): panels A-C only, with the poster's lab axes (poster_lab_axes: regular-weight
% text) and B's mouse key moved off the data. Box 2 is printed x1.398 larger than the poster's other panels,
% so these paper type sizes already read at ~25 pt. Output poster/sfn2026/panels/poster/box2/; paper untouched.
global POSTER_BOX2                             %#ok<GVMIS>
poster = ~isempty(POSTER_BOX2) && POSTER_BOX2;
if poster
    out = fullfile(root,'poster','sfn2026','panels','poster','box2');
    if ~exist(out,'dir'), mkdir(out); end
    addpath(fullfile(root,'poster','sfn2026'));
end
% 48 x 36 in poster (2026-11-11, method approved by Aditya: "approve"): box 2's plots are s times larger
% (s per panel from poster_box2_48.py factors, panels/poster/box2_48/grow.json) while type, lines, ticks and
% markers keep the size of the rest of the poster: printed on a page s times larger (save_panel). Output box2_48/.
global POSTER_BOX2_48                          %#ok<GVMIS>
if poster && ~isempty(POSTER_BOX2_48) && POSTER_BOX2_48
    out = fullfile(root,'poster','sfn2026','panels','poster','box2_48');
    assert(isfile(fullfile(out,'grow.json')), 'run poster_box2_48.py factors first');
end
en = char(8211);

H = 3.0;  y0 = 0.72;  yh = 1.90;              % row height; plot box bottom and height (cm)

%% A: traces at five amplitudes; the key goes in a right margin, off the traces
f = open_panel(src,'A',4.1,H);  a = only_ax(f);
% 2026-11-30 (Nick's review of 11-03; Aditya: "shadin only on the highest amp, remove the modelfit window add
% a bracket at bottom of figre"): trace_overlay now draws a +/-1 SEM band on the top amplitude only and a
% tagged bracket for the fit window, so the y range is set from the visible data here instead of the fixed
% [-8.3 5.89] that the SD bands needed. Laser row above the data, scale bars and bracket at the bottom.
axH = 2.26;                                    % plot box height, cm (pin below)
xl = a.XLim;
L = findall(a,'Type','line');  P = findall(a,'Type','patch');  T = findall(a,'Type','text');
tr = L(arrayfun(@(o) numel(o.XData) > 100, L));                 % mean traces
bd = P(arrayfun(@(o) numel(o.XData) > 100, P));                 % error band(s)
vis = @(o) double(o.YData(o.XData >= xl(1) & o.XData <= xl(2)));   % patch data can be single
dat = [tr; bd];
ylo = min(arrayfun(@(o) min(vis(o)), dat));  yhi = max(arrayfun(@(o) max(vis(o)), dat));
rng = yhi - ylo;
las = L(arrayfun(@(o) all_equal(o.Color,[1 0 0]), L));  assert(isscalar(las));
lb = yhi + 0.10*rng;  lh = 0.10*rng;                            % laser baseline and pulse height
las.YData = lb + [0 0 lh lh 0 0];  las.LineWidth = 0.75;
ybot = ylo - 0.07*rng;  ytop = lb + lh + 0.03*rng;
a.YLim = [ybot ytop];
u = (ytop - ybot) / axH;                                        % data units per cm
for o = L'
    if numel(o.XData) > 100
        o.LineWidth = 1.0;
    elseif numel(o.XData) == 2 && all_equal(o.Color,[0 0 0])  % scale bars: corner at the bottom left
        if o.XData(1) == o.XData(2), o.YData = ybot + [0 1]; else, o.YData = [ybot ybot]; end
        o.LineWidth = 1.0;
    elseif strcmp(o.Tag,'fitwin_bracket')                       % bracket at the bottom, ends point up
        o.YData = ybot + [0.08 0 0 0.08]*u;  o.LineWidth = 0.5;  o.Color = [0.3 0.3 0.3];
    end
end
for o = T'
    s = string(o.String);
    if contains(s,'dF/F'), o.String = ['1% ' char(916) 'F/F']; o.Position(2) = ybot; o.FontWeight = 'bold'; end
    if contains(s,'250 ms'), o.Position(2) = ybot - 0.10*u; end
    if strcmp(o.Tag,'fitwin_label')            % short label: "Model fit window" ran into "250 ms"
        o.String = 'Fit window';  o.Position(2) = ybot - 0.10*u;  o.VerticalAlignment = 'top';
    end
    if strcmp(s,'Laser'), o.Position(2) = lb + 0.02*rng; end
end
pin(a,[0.34 0.38 2.58 axH]);                   % 2.58 (was 2.72): the taller traces met the legend swatches
lg = findall(f,'Type','legend');
lg.ItemTokenSize = [6 6];  lg.FontSize = 6;  lg.FontWeight = 'bold';
lg.Location = 'none';  pin(lg,[3.02 0.45 1.08 1.30]);   % y 0.45 (was 0.70): first rows clear the trace ends
if poster   % v7 (Aditya 2026-11-10: box 2's panels need titles): one line above the fit-window label
    f.UserData(2) = H + 0.40;
    text(a, 0, 2.26 + 0.32, 'Average response by laser power', 'Units','centimeters', 'FontSize',8, 'FontName','Arial', ...
        'HorizontalAlignment','left', 'VerticalAlignment','bottom');
end
save_panel(f, out, 'A');

%% B: suppression vs laser power, real axes
f = open_panel(src,'B',3.7,H);  a = only_ax(f);
jnAxes(a);
pin(a,[0.98 y0 2.66 yh]);
for o = findall(a)'
    switch o.Type
        case 'line'
            if numel(o.XData) == 100, o.LineWidth = 1.0; elseif numel(o.XData) == 2, o.LineWidth = 0.5; end
        case 'text'
            s = strjoin(string(o.String),'|');
            if contains(s,'Evoked')
                o.String = {'Evoked suppression', ['(% \DeltaF/F, 0' en '200 ms)']};
                o.Units = 'centimeters';  o.Position = [-0.70 yh/2-0.10 0];  o.FontSize = 7;   % 0.10 cm down: centred on the box, the long line touched the top of the page
            end
    end
end
% one row per mouse; the pitch keeps 6 pt rows apart at this box height
yy = struct('m5a',-1.68,'m5b',-2.04,'m1b',-2.40,'m3c',-2.76);
for o = findall(a,'Type','text')'
    s = string(o.String);
    if isscalar(s) && startsWith(s,'Mouse')
        k = lower(strrep(s,'Mouse ','m'));  o.Position(1:2) = [0.30 yy.(k)];  o.FontSize = 6;   % lower left, below the steep Mouse 3c line
    end
end
if poster   % v7 (Aditya 2026-11-10): no mouse names; a title, and a note that each line is one session.
    % The key's labels are counted and then deleted; the plot box takes the key's old margin.
    ids = {};
    for o = findall(a,'Type','text')'
        s = string(o.String);
        if isscalar(s) && startsWith(s,'Mouse'), ids{end+1} = char(erase(s,'Mouse ')); delete(o); end %#ok<AGROW>
    end
    nMice = numel(unique(cellfun(@(c) c(1:end-1), ids, 'UniformOutput', false)));   % '5a','5b' = mouse 5
    f.UserData(1:2) = [4.8 H+0.40];
    pin(a,[0.98 y0 3.50 yh]);
    text(a, 0, yh + 0.32, 'Suppression vs laser power', 'Units','centimeters', 'FontName','Arial', 'FontSize',8, ...
        'HorizontalAlignment','left', 'VerticalAlignment','bottom');
    text(a, 0, yh + 0.06, sprintf('One line per session (%d sessions, %d mice)', numel(ids), nMice), ...
        'Units','centimeters', 'FontName','Arial', 'FontSize',7.5, 'Color',[0.35 0.35 0.35], ...
        'HorizontalAlignment','left', 'VerticalAlignment','bottom');
end
a.XLabel.String = 'Laser power (mW)';
save_panel(f, out, 'B');

%% C: held-out fit, one session; the key sits in the empty lower right
f = open_panel(src,'C',4.9,H);  a = only_ax(f);
for o = findall(a,'Type','text')', if startsWith(string(o.String),'Mouse'), delete(o); end, end
jnAxes(a);
pin(a,[0.82 y0 3.98 yh]);
a.YTick = -4:2:2;  a.XLabel.String = 'Time from onset (s)';
a.Title.String = 'Held-out LTI fit, Mouse 1b';
lg = findall(f,'Type','legend');
lg.ItemTokenSize = [7 6];  lg.FontSize = 6;  lg.FontWeight = 'bold';
lg.Location = 'none';  pin(lg,[2.60 0.80 2.20 0.98]);
if poster   % v7 (Aditya 2026-11-10): no mouse name; the plot widens into the row the bullets left, and the
    % legend's line samples are long enough to show the model's dashes
    f.UserData(1) = 7.0;
    pin(a,[0.82 y0 5.95 yh]);
    a.Title.String = 'Linear model vs held-out trials';
    lg.String{end} = 'model';
    lg.ItemTokenSize = [20 6];
    % 0.16 cm higher than v7-v11a: at 48 in with the longer Introduction C prints at 0.95 with its type held,
    % so the legend sat on the axis and the 0.4 tick ran into "model" (2026-11-11)
    pin(lg,[4.30 0.94 2.40 1.02]);
end
save_panel(f, out, 'C');
if poster, return; end                         % the poster uses A-C only

%% D: held-out R2 per session; short title, level ticks
f = open_panel(src,'D',3.3,H);  a = only_ax(f);
jnAxes(a);
pin(a,[0.72 y0 2.52 yh]);
a.XAxis.FontSize = 6;  xtickangle(a,0);  a.YTick = 0.2:0.2:1;
a.YLabel.String = 'Held-out R^2';  a.Title.String = 'LTI validation';
for o = findall(a,'Type','text')', o.FontSize = 6; end
for o = findall(a,'Type','line')', if numel(o.XData) == 2, o.LineWidth = 0.75; end, end
save_panel(f, out, 'D');

%% E: model swap; larger cell numbers
f = open_panel(src,'E',4.7,H);  a = only_ax(f);
jnAxes(a);
pin(a,[1.08 y0 2.60 yh]);
a.XLabel.String = 'Applied to session';  a.YLabel.String = 'Model from session';
for o = findall(a,'Type','text')', o.FontSize = 6; end
cb = findall(f,'Type','colorbar');
pin(cb,[3.76 y0 0.13 yh]);
cb.Ticks = 0:0.5:1;  cb.FontSize = 6;  cb.FontWeight = 'normal';  cb.Label.FontSize = 6;  cb.Label.FontWeight = 'bold';
save_panel(f, out, 'E');

%% F: time constants; same row order as D and E, key in the band below the rows
f = open_panel(src,'F',3.5,H);  a = only_ax(f);
jnAxes(a);
a.YDir = 'reverse';  a.YLim = [0.4 5.1];
a.XLabel.String = '';  a.Title.String = '';     % stored label positions do not follow the flipped axis
text(a, 0.5, -0.22, '\tau (s)', 'Units','normalized', 'HorizontalAlignment','center', 'VerticalAlignment','top', 'FontSize',7, 'FontWeight','bold');
text(a, 0.5, 1.03, 'Timescales', 'Units','normalized', 'HorizontalAlignment','center', 'VerticalAlignment','bottom', 'FontSize',7, 'FontWeight','bold');
pin(a,[0.72 y0 2.68 yh]);
for o = findall(a,'Type','text')', if contains(string(o.String),' s') && ~contains(string(o.String),'tau'), o.FontSize = 6;  o.Position(1:2) = [0.122 0.60]; end, end
lg = findall(f,'Type','legend');
lg.ItemTokenSize = [6 6];  lg.FontSize = 6;  lg.FontWeight = 'bold';  lg.Orientation = 'horizontal';
lg.Location = 'none';  pin(lg,[1.05 0.74 2.30 0.24]);
save_panel(f, out, 'F');

%% G: state dependence; one-line axis names by frequency, legend off the data
f = open_panel(src,'G',8.4,H);
tl = findall(f,'Type','tiledlayout');
ax = flipud(findall(f,'Type','axes'));         % motion, relative, absolute
names = {'Motion', ['Relative 1' en '4 Hz'], ['Absolute 1' en '4 Hz']};
order = zeros(1,3);
for k = 1:3
    xl = strjoin(string(ax(k).XLabel.String),' ');
    if contains(xl,'Motion'), order(k) = 1; elseif contains(xl,'relative'), order(k) = 2; else, order(k) = 3; end
end
[~,ix] = sort(order);  ax = ax(ix);
delete(findall(f,'Type','legend'));
for k = 1:3
    jnAxes(ax(k));  ax(k).XLabel.String = names{k};
    if k > 1, set(ax(k),'YTick',[],'YColor','none'); end
end
ax(1).YTick = 0.5:0.5:1.5;
ax(1).YLabel.String = {'Trial-to-trial', 'variability (\times typical)'};
title(tl, '');  title(ax(2), 'Response variability by state', 'FontSize', 7, 'FontWeight', 'bold');
tl.TileSpacing = 'compact';
tl.Units = 'centimeters';  tl.InnerPosition = [1.12 y0 7.20 yh];
lns = findobj(ax(1),'Type','line','Marker','o','-depth',1);
hS = lns(arrayfun(@(l) strcmp(l.LineStyle,'-') && all_equal(l.Color,[0 0 0]), lns));
hC = lns(arrayfun(@(l) strcmp(l.LineStyle,'--'), lns));
lg = legend(ax(1), [hS hC], {'Stim','Stimulus-free'}, 'Box','off', 'FontSize',6, 'FontWeight','bold');
lg.ItemTokenSize = [8 6];
drawnow;
lg.Location = 'none';  pin(lg,[1.14 y0+0.12 1.60 0.48]);
save_panel(f, out, 'G');
end

% ---------------------------------------------------------------------------------------------------
function f = open_panel(src, n, W, H)
o = openfig(fullfile(src,[n '.fig']),'invisible');
f = figure('Visible','off','MenuBar','none','ToolBar','none','Units','centimeters','Color','w', ...
           'Position',[2 2 12 6],'UserData',[W H]);
kids = allchild(o);
keep = kids(ismember(string(get(kids,'Type')), ["axes" "legend" "colorbar" "tiledlayout"]));
copyobj(keep, f);
close(o);
end

function pin(h, pos)
% Fix a position in cm for good. The stored axes keep an outer-position constraint, and MATLAB's lazy layout
% then shrank the plot box by a different amount from one run to the next. save_panel re-applies and checks it.
if isprop(h,'PositionConstraint'), h.PositionConstraint = 'innerposition'; end
h.Units = 'centimeters';  h.Position = pos;  setappdata(h,'pinned',pos);
end

function a = only_ax(f)
a = findall(f,'Type','axes');
assert(isscalar(a));
end

function tf = all_equal(a,b)
tf = isequal(a(:)',b(:)');
end

function s = box2_grow(out, n)
% s for panel n (A-C) on the 48 x 36 in poster, from box2_48/grow.json; 1 for the 54 in prints (box2/).
s = 1;
j = fullfile(out, 'grow.json');
if endsWith(out, 'box2_48') && isfile(j)
    g = jsondecode(fileread(j));
    assert(isfield(g, n), 'grow.json has no factor for %s', n);
    s = g.(n);
end
end

function shrink_type(f, k)
% SfN poster v5 (2026-11-10, approved by Aditya: "approve"): box 2 is placed 1.398x larger than the poster's
% other panels (K2 in poster_swap_all.py), so its type printed at ~24-27 pt against ~20-23 pt elsewhere.
% poster_type sets the poster standard (7 / 7.5 / 8 pt at panel size); this scales type, lines, ticks and
% markers by k = 1/1.398 so they print the same size as in the other boxes. Every size is read first and
% then set, so an axes' FontSize change can't rescale its labels a second time. Geometry is untouched.
h = findall(f, '-property', 'FontSize');
fs = arrayfun(@(o) o.FontSize, h);
for j = 1:numel(h), h(j).FontSize = fs(j) * k; end
for o = findall(f, '-property', 'LineWidth').', o.LineWidth = o.LineWidth * k; end
for o = findall(f, '-property', 'MarkerSize').', o.MarkerSize = o.MarkerSize * k; end
for o = findall(f, 'Type', 'scatter').', o.SizeData = o.SizeData * k^2; end
for o = findall(f, 'Type', 'errorbar').', o.CapSize = o.CapSize * k; end
for a = findall(f, 'Type', 'axes').', a.TickLength = a.TickLength * k; end
end

function save_panel(f, out, n)
% print on a page the same size as the 12 x 6 cm window, then fig2_jn_crop.py keeps the bottom-left canvas
% and checks the type sizes. Not exportgraphics, which scaled by an on-screen window size that changed
% between calls (type came out 5.5 or 8.5 pt instead of 6). print scales positions by page/window, so the
% window size is checked too.
W = f.UserData(1);  H = f.UserData(2);
global PAPER_LABSTYLE POSTER_BOX2              %#ok<GVMIS>
sp = box2_grow(out, n);                        % 1 except on the 48 x 36 in poster
if ~isempty(POSTER_BOX2) && POSTER_BOX2, poster_type(f); poster_lab_axes(f); shrink_type(f, 1 / 1.398);
    % 48 in: the page is sp times larger (below), which scales positions only; fonts, line widths and markers
    % keep their point size. Tick lengths (a fraction of the axes) would grow with the axes, so hold them.
    % (Scaling the type by 1/sp instead failed: print rounds font sizes to 0.5 pt, so 5/1.31 = 3.81 came out 3.5.)
    if sp ~= 1, for a = findall(f, 'Type', 'axes').', a.TickLength = a.TickLength / sp; end, end
elseif ~isempty(PAPER_LABSTYLE) && PAPER_LABSTYLE, sls_style_fig(f); end
drawnow;
pinned = findall(f,'-function',@(h) isappdata(h,'pinned'));
for h = pinned', h.Position = getappdata(h,'pinned'); end
drawnow;
for h = pinned'
    p = getappdata(h,'pinned');  q = h.Position;
    if strcmp(h.Type,'legend')      % a legend sizes itself to its text around the requested centre
        q = q(1:2) + q(3:4)/2;  p = p(1:2) + p(3:4)/2;
    end
    assert(norm(q - p) < 0.02, '[F2JN] %s: %s moved to %s', n, h.Type, mat2str(h.Position,4));
end
assert(all(abs(f.Position(3:4) - [12 6]) < 0.05), '[F2JN] %s: window is %.2f x %.2f', n, f.Position(3:4));
set(f,'PaperUnits','centimeters','PaperPositionMode','manual','PaperSize',[12 6] * sp,'PaperPosition',[0 0 12 6] * sp,'InvertHardcopy','off');
% print sometimes squeezes the page vertically by 9%, at random: check each print and print again if so
pdf = fullfile(out,[n '.pdf']);
chk = fullfile(fileparts(mfilename('fullpath')),'fig2_jn_boxcheck.py');
poster = ~isempty(POSTER_BOX2) && POSTER_BOX2;
if poster   % poster: print sometimes puts a gap in a word ("pow er"); plain texts of 10+ characters are checked
    s = arrayfun(@(t) t.String, findall(f,'Type','text'), 'UniformOutput', false);
    s = s(cellfun(@(c) ischar(c) && isrow(c) && numel(c) >= 10 && ~any(ismember(c,'\^_{}')), s));
    lst = [tempname '.txt'];  fid = fopen(lst,'w','n','UTF-8');  fprintf(fid,'%s\n',s{:});  fclose(fid);
    tchk = fullfile(fileparts(fileparts(mfilename('fullpath'))),'poster','sfn2026','poster_textcheck.py');
end
for attempt = 1:10
    print(f, pdf, '-dpdf', '-vector');
    [st, txt] = system(sprintf('python -X utf8 -I "%s" "%s" %s %.4f', chk, pdf, n, sp));
    if st == 0 && poster, [st, txt] = system(sprintf('python -X utf8 -I "%s" "%s" "%s"', tchk, pdf, lst)); end
    if st == 0, break; end
    f.Position(4) = 6.05;  drawnow;  f.Position(4) = 6;  drawnow;   % force a new layout of the window
end
assert(st == 0, '[F2JN] %s failed the box check after %d prints: %s', n, attempt, txt);
if attempt > 1, fprintf('[F2JN] %s needed %d prints\n', n, attempt); end
fid = fopen(fullfile(out,[n '.size']),'w');  fprintf(fid,'%.4f %.4f', W, H);  fclose(fid);
fprintf('[F2JN] %s canvas %.2f x %.2f cm\n', n, W, H);
close(f);
end
