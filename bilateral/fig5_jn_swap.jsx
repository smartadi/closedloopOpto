// Refresh panel C of JN Figure 5 (paper/figures_final/jn/Figure5.ai) with the current
// paper/figures_final/panels/figure5/sine_5C_trialavg_AL_0048_2026-07-14_1.pdf.
// Panel C is a linked PlacedItem. It is removed and placed again so its page's top-left sits where the
// old one was. Every other item (panels, letters, the 5A schematic) is left alone. Writes Figure5.ai and
// Figure5.pdf and returns the old and new size in pt and the top-left used.
// Stops without touching anything if Figure5.ai is already open in Illustrator.
// Run: win32com Dispatch('Illustrator.Application').DoJavaScriptFile(<this file>).
// RESEARCH L-2026-12-02-d (5C band +/-SD -> +/-SEM).
(function () {
  app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;
  var ROOT = '/c/Users/aditya/Documents/projects/brain_paper/paper/figures_final/';
  var NAME = 'sine_5C_trialavg_AL_0048_2026-07-14_1.pdf';
  var F = new File(ROOT + 'jn/Figure5.ai');
  for (var d0 = 0; d0 < app.documents.length; d0++)
    if (app.documents[d0].fullName.fsName == F.fsName) return 'Figure5.ai is open in Illustrator: close it first (not touched)';
  var src = new File(ROOT + 'panels/figure5/' + NAME);
  if (!src.exists) return 'missing ' + NAME;
  var doc = app.open(F);
  var L = doc.layers[0], i, q = null, hits = 0;
  for (i = 0; i < L.placedItems.length; i++) {
    var fn = '';
    try { fn = L.placedItems[i].file.name; } catch (e) {}
    if (fn == NAME) { q = L.placedItems[i]; hits++; }
  }
  if (hits != 1) { doc.close(SaveOptions.DONOTSAVECHANGES); return 'expected 1 link to ' + NAME + ', found ' + hits; }
  var crop = app.preferences.PDFFileOptions.pDFCropToBox;
  app.preferences.PDFFileOptions.pDFCropToBox = PDFBoxType.PDFMEDIABOX;
  var qb = q.geometricBounds;
  q.remove();
  var p = L.placedItems.add();
  p.file = src;
  var b = p.geometricBounds;
  p.translate(qb[0] - b[0], qb[1] - b[1]);
  var nb = p.geometricBounds;
  app.preferences.PDFFileOptions.pDFCropToBox = crop;
  for (i = 0; i < L.textFrames.length; i++) L.textFrames[i].zOrder(ZOrderMethod.BRINGTOFRONT);   // letters on top

  var s = new IllustratorSaveOptions(); s.pdfCompatible = true; s.embedLinkedFiles = false;
  doc.saveAs(F, s);
  var o = new PDFSaveOptions(); o.pDFPreset = '[Illustrator Default]'; o.preserveEditability = true; o.viewAfterSaving = false;
  doc.saveAs(new File(ROOT + 'jn/Figure5.pdf'), o);
  doc.close(SaveOptions.DONOTSAVECHANGES);
  var msg = NAME + ' old ' + (qb[2] - qb[0]).toFixed(2) + 'x' + (qb[1] - qb[3]).toFixed(2) + ' new ' + (nb[2] - nb[0]).toFixed(2) + 'x' + (nb[1] - nb[3]).toFixed(2) + ' at ' + qb[0].toFixed(2) + ',' + qb[1].toFixed(2);
  var log = new File(ROOT + 'jn/fig5_swap.log');
  log.encoding = 'UTF-8'; log.open('w'); log.write(msg); log.close();
  return msg;
})();
