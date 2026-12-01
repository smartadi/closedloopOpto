// Refresh JN Figure 3 (paper/figures_final/jn/Figure3.ai) with the current panels in
// paper/figures_final/panels/figure3/. Each panel in the .ai is either a link (panel_A) or an embedded
// PDF, i.e. a clipped group whose clip path is the panel's page at scale 1. Each one is replaced by a
// link to the current file, placed so its page's top-left sits where the old page's top-left was.
// Letters and anything else in the .ai are left alone. Writes Figure3.ai and Figure3.pdf and returns
// one line per panel (old and new page size in pt, top-left used).
// Run: win32com Dispatch('Illustrator.Application').DoJavaScriptFile(<this file>).
(function () {
  app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
  var ROOT = '/c/Users/aditya/Documents/projects/brain_paper/paper/figures_final/';
  var PAN = ROOT + 'panels/figure3/';
  // old page top-left (x, y in pt, Illustrator coordinates) -> panel file; from the 11-03 assembly
  var MAP = [
    [3.23, -94.98, 'panel_B.pdf'],                // B trial-averaged response
    [3.73, -183.83, 'panel_C.pdf'],               // C trial-averaged stimulation
    [282.47, -3.91, 'panel_D.pdf'],               // D variance, single session
    [398.57, -1.70, 'all_variance_sessions.pdf'], // E variance, average across sessions
    [278.10, -93.42, 'panel_E.pdf'],              // F trial RMSE violin
    [394.93, -90.41, 'all_average_sessions.pdf'], // G trial-averaged tracking error
    [277.47, -180.38, 'MSE_ratio_by_window.pdf'], // H CL/OL RMSE ratio
    [392.93, -180.38, 'variance_ratio_by_window.pdf'] // I CL/OL variance ratio
  ];
  for (var d0 = app.documents.length - 1; d0 >= 0; d0--)   // a failed earlier run can leave it open, edited
    if (app.documents[d0].name == 'Figure3.ai') app.documents[d0].close(SaveOptions.DONOTSAVECHANGES);
  var doc = app.open(new File(ROOT + 'jn/Figure3.ai'));
  var L = doc.layers[0], out = [], i, j;
  var crop = app.preferences.PDFFileOptions.pDFCropToBox;
  app.preferences.PDFFileOptions.pDFCropToBox = PDFBoxType.PDFMEDIABOX;

  function place(name, x, y) {
    var f = new File(PAN + name);
    if (!f.exists) throw new Error('missing ' + name);
    var p = L.placedItems.add();
    p.file = f;
    var b = p.geometricBounds;
    p.translate(x - b[0], y - b[1]);
    return p;
  }
  function near(a, b) { return Math.abs(a - b) < 0.6; }

  // embedded panels: outer group -> clipped group -> clip path = old page
  var groups = [];
  for (i = 0; i < L.pageItems.length; i++) {
    var g = L.pageItems[i];
    if (g.parent !== L || g.typename != 'GroupItem') continue;
    groups.push(g);
  }
  for (j = 0; j < MAP.length; j++) {
    var hit = -1, clip = null;
    for (i = 0; i < groups.length && hit < 0; i++) {
      var inner = groups[i].pageItems[0];
      if (!inner || inner.typename != 'GroupItem' || !inner.clipped) continue;
      for (var k = 0; k < inner.pageItems.length; k++) {
        var c = inner.pageItems[k];
        if (c.typename == 'PathItem' && c.clipping) {
          var cb = c.geometricBounds;
          if (near(cb[0], MAP[j][0]) && near(cb[1], MAP[j][1])) { hit = i; clip = cb; }
          break;
        }
      }
    }
    if (hit < 0) throw new Error('no embedded panel at ' + MAP[j][0] + ',' + MAP[j][1] + ' for ' + MAP[j][2]);
    var oldW = clip[2] - clip[0], oldH = clip[1] - clip[3];
    groups[hit].remove();
    groups.splice(hit, 1);   // a removed item is invalid; drop it before the next search
    var p = place(MAP[j][2], clip[0], clip[1]);
    var nb = p.geometricBounds;
    out.push(MAP[j][2] + ' old ' + oldW.toFixed(2) + 'x' + oldH.toFixed(2) + ' new ' + (nb[2] - nb[0]).toFixed(2) + 'x' + (nb[1] - nb[3]).toFixed(2) + ' at ' + clip[0].toFixed(2) + ',' + clip[1].toFixed(2));
  }
  // linked panel_A: re-place so the link is refreshed, same top-left
  for (i = L.placedItems.length - 1; i >= 0; i--) {
    var q = L.placedItems[i], fn = '';
    try { fn = q.file.name; } catch (e) {}
    if (fn == 'panel_A.pdf' && near(q.geometricBounds[0], 2.23)) {
      var qb = q.geometricBounds;
      q.remove();
      var pa = place('panel_A.pdf', qb[0], qb[1]);
      var ab = pa.geometricBounds;
      out.push('panel_A.pdf old ' + (qb[2] - qb[0]).toFixed(2) + 'x' + (qb[1] - qb[3]).toFixed(2) + ' new ' + (ab[2] - ab[0]).toFixed(2) + 'x' + (ab[1] - ab[3]).toFixed(2) + ' at ' + qb[0].toFixed(2) + ',' + qb[1].toFixed(2));
      break;
    }
  }
  // keep the letters on top
  for (i = 0; i < L.textFrames.length; i++) L.textFrames[i].zOrder(ZOrderMethod.BRINGTOFRONT);
  app.preferences.PDFFileOptions.pDFCropToBox = crop;

  var s = new IllustratorSaveOptions(); s.pdfCompatible = true; s.embedLinkedFiles = false;
  doc.saveAs(new File(ROOT + 'jn/Figure3.ai'), s);
  var o = new PDFSaveOptions(); o.pDFPreset = '[Illustrator Default]'; o.preserveEditability = true; o.viewAfterSaving = false;
  doc.saveAs(new File(ROOT + 'jn/Figure3.pdf'), o);
  doc.close(SaveOptions.DONOTSAVECHANGES);
  var log = new File('/c/Users/aditya/Documents/projects/brain_paper/paper/figures_final/jn/fig3_swap.log');
  log.encoding = 'UTF-8'; log.open('w'); log.write(out.join('\n')); log.close();
  return out.join('\n');
})();
