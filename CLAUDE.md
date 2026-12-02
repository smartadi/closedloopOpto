# CLAUDE.md — Brain Paper

## Mandatory: Log every significant session action

After **any** of the following, append an entry to the `## Change Log` section of `RESEARCH.md`:
- Editing a MATLAB script (even a small fix)
- Discovering a bug, artifact, or unexpected data behaviour
- Running an analysis and observing a result
- Changing a figure, axis, or export parameter
- Deciding *not* to do something for a non-obvious reason

**Format:**
```
### YYYY-MM-DD — <one-line title>
**Changed/Found:** `<script.m>` — <what specifically changed or was found>
**Why:** <reason, constraint, or observation that motivated it>
**Next:** <what should be verified or done as a follow-up>
```

### Airtight logging rules (non-negotiable)

1. **Log immediately** after the triggering action — before starting the next task and before ending the turn. Never defer "until later".
2. **One entry per logical change.** Never batch unrelated edits into one entry; never collapse a multi-script change into a single line.
3. **All four fields required.** No blank `Why:` or `Next:`. If a follow-up is truly none, write `Next: none`.
4. **Use today's real date** (`currentDate` in context), `YYYY-MM-DD`. Never guess or reuse a prior date.
5. **Newest entry on top** of the `## Change Log` section, directly under the `## Change Log` header.
6. **End-of-turn self-audit:** before finishing any turn that edited a script, ran an analysis, changed a figure, or found a bug — confirm a matching Change Log entry exists. If not, add it before replying.
7. **Failures and dead-ends get logged too** (rejected approaches, bugs, "decided not to" — these are the most valuable entries to future-you).

One entry per change. Do not skip — the log is the primary record between git commits.

---

## Vault worklog (cross-project hub)

The cross-project hub moved from the OneDrive `Research Hub.md` to the private GitHub repo **`smartadi/research-hub`** (local clone: `C:\Users\aditya\Documents\projects\research-hub`). Its `CLAUDE.md` holds the full session loop; the short version for this project:

- **Session start:** `git pull` in the hub clone, read its `STATUS.md`, and run `gh issue list -R smartadi/research-hub --label brain-paper` for pending asks.
- **Session end (only if real work happened):** append **one** plain-language entry to the hub's `WORKLOG.md`, directly under the marker, newest on top: `### YYYY-MM-DD · Brain Paper — <one-line title>` then **Done / Found / Next** (real current date). Update `projects/brain-paper.md` (`focus` / `next` / `updated`, each ≤250 chars, replace don't append) if they changed; commit and push.
- `RESEARCH.md` here stays the granular per-change log; don't paste it into the worklog. Don't edit the hub's `STATUS.md` (generated) or `PLANNER.md` (Aditya's).

---

## Git commit & push discipline

The Change Log is the record *between* commits; commits + push are the durable record. Keep them tight.

1. **Branch:** work on `alpha` (current). **Never commit directly to `main`.** If on `main`, create/switch to a feature branch first.
2. **Commit at every logical unit** — a finished analysis, a working figure, a bug fix. Don't let the working tree accumulate a day's worth of unrelated changes in one commit.
3. **Push after every commit** (or at minimum at the end of every working session). Unpushed work is unbacked-up work — and this repo now syncs across **two machines** (lab PC + home PC), so an unpushed commit on one PC is a merge conflict waiting to happen on the other. Push is both the backup and the sync.
4. **Before committing:** stage intentionally (`git add` specific files, not blind `git add -A`); confirm the corresponding `RESEARCH.md` Change Log entry is included in the same commit so log and code move together.
5. **Commit message:** imperative one-line summary (≤72 chars), matching the style of recent commits (e.g. `Add cl_mse_factors.m: CL MSE variance decomposition`). Body only if the why isn't obvious.
6. **Never** `--force`, `--no-verify`, or rewrite pushed history unless the user explicitly asks.
7. **End-of-session checklist:** (a) Change Log up to date → (b) commit staged work → (c) `git push`. State to the user whether the push succeeded.

### Two-machine sync (lab PC ⇄ home PC)

This repo lives on both PCs. To never hit merge conflicts:
- **At session start, before touching anything:** `git sync` (alias for `git pull --rebase --autostash`) so you build on whatever the other PC pushed.
- **At session end / every logical unit:** commit, then `git sync` (pull-rebase then push). Never walk away with unpushed commits or uncommitted work.
- Data, plots, talk decks, and manuscript panels are **git-ignored** (they don't sync via git — data stays lab-PC-local, decks sync via OneDrive). Only code + docs move over git.

---

## File size & rotation limits

Keep the coordination files scannable. Check these at the **end of each session**; if a cap is exceeded, rotate before finishing.

**RESEARCH.md — soft cap 1000 lines.**
- When exceeded, move the **oldest** entries (keep the most recent ~50 entries / ~3 months in place) into `RESEARCH_archive_YYYYHn.md` (e.g. `RESEARCH_archive_2026H1.md`).
- Leave a one-line pointer at the bottom of the live `## Change Log`: `<!-- older entries → RESEARCH_archive_2026H1.md -->`.
- Never delete entries — archive only. Grep both live + archive when searching history.

**TASKS.md — keep the whole file ≤ ~120 lines.**
- `## ✅ Recently done`: **hard cap 10 items.** When adding an 11th, delete the oldest (it already lives in RESEARCH.md / FINDINGS.md, so nothing is lost).
- `🟢 Deferred`: prune items that have gone stale or been superseded; don't let it grow unbounded.
- Completed 🔴/🟡 items move to `✅ Recently done` (with date), they are not left checked in place.

**FINDINGS.md — no line cap**, but a finding that is fully written into the manuscript and needs no further analysis may be marked `Status: CLOSED (in paper §X)` and is eligible to move to a `FINDINGS_archive.md` if the file gets unwieldy.

---

## Journal glean loop

`JOURNAL.md` is the freeform diary (no template, newest on top). At session start,
**read new JOURNAL.md entries** and glean from them:
- action items → `TASKS.md` (assign 🔴/🟡/🟢 tier)
- answered questions / results → `FINDINGS.md`
- concrete script/figure changes → `RESEARCH.md` change log

Never delete or rewrite the user's journal prose. After gleaning an entry, append a
`↳ gleaned: TASKS#… / FINDINGS#…` line under it. When a TASKS item is completed, move
it to the `## ✅ Recently done` section (with date) before pruning.

---

## Area detection and context loading

**Infer the area from the first message** (impulse / controller / paper-writing).
Then read the matching sub-area CLAUDE.md before starting work. Do not read more than one.

| Trigger words | Sub-area file to read |
|---|---|
| impulse, TF fit, dose-response, AL_0041 | `impulse-analysis/CLAUDE.md` |
| controller, plottingScript, CL vs OL, MSE, sessions | `controller-analysis/CLAUDE.md` |
| manuscript, LaTeX, results_edit, paper, Overleaf | `paper-writing/CLAUDE.md` |
| bilateral, AL_0048, dual opsin, excitatory, inhibitory, galvo, variable ref, tuning, grid sweep, gradient descent, photostim site-grid, opto_brainGrid | `bilateral/CLAUDE.md` |
| controller grid, gain grid, gain sweep, Kp Ki sweep, cost surface, J(Kp,Ki), auto-tune, auto-tuning, tuning methodology | `controller-tuning/CLAUDE.md` |
| explore, staging, inspect, vibe, server root, list files | `explore/CLAUDE.md` |

> Disambiguation: AL_0034 / AL_0033 controller-gain grids + auto-tuning → `controller-tuning`.
> AL_0048 dual-opsin Kp/Ki sweep + gradient descent → `bilateral`.
> AL_0048/AL_0046 galvo photostim *site* grid (spatial mapping) → `bilateral/grid/` (Python).

After reading the sub-area file, also check:
- `TASKS.md` for the current priority tier
- `FINDINGS.md` for relevant completed findings (grep by keyword, not full read)
- `MEETINGS.md` for relevant Nick decisions (grep by date, not full read)

---

## Context management rules

**Never read a large script in full.** Always:
1. `Grep` to locate the section (function name, `%%` header, keyword).
2. `Read` with `offset` + `limit` for that section only.

**Never re-read a file** already read this session unless you edited it.

**Never load multiple large files at once.** One relevant section at a time.

**For the change log:** `Grep RESEARCH.md` with a date or keyword. Never read in full.

**For FINDINGS.md:** Grep by keyword (e.g. "contralateral", "variance", "TF"). Never read in full once it grows large.

---

## Export format rule

**Never export a figure to PDF unless explicitly told it is a paper panel.**
- Default: `exportgraphics(..., 'Resolution', 300)` → `.png`
- PDF only for panels listed in `PAPER.md` under "Paper panels in use", or user says "paper panel / paper figure".
- If unsure, use PNG.

## Finalized-panels rule (Illustrator pull-folder)

**A panel is "final" iff it is listed in `paper/figures_final/MANIFEST.txt`.** That folder
(`paper/figures_final/panels/<figure>/`) is the ONLY place to pull panels into Illustrator —
it holds the locked set and nothing else. The scattered `paper/images/figureN/` dirs are
working dirs full of superseded/exploratory panels; never point the assembly at them.

**ONE folder, and it is written by the producers** (consolidated 2026-10-02). `paper/figures_v3/`
is deleted and `paper/figures_v2/` is **retired** (2026-10-03, archived to `paper/_retired/`) —
there is no second "final" folder. Producers write their working copy to `paper/images/<figN>/`. Panels land in `panels/<section>/` in
JNeurosci house style via `utils/paper_final_mirror.m`, which both `paperExport.m` and
`jnExport.m` call. To rebuild: `global PAPER_FINAL; PAPER_FINAL = true;` then run the producer.
The mirror writes a panel ONLY if its basename is in `MANIFEST.txt`.

- **When a panel is locked in:** add its line under the right `[section]` in `MANIFEST.txt`,
  then re-run its producer with `PAPER_FINAL` on.
- **When a panel is retired/superseded:** delete its line and run `collect_final_panels`.
- The collector now **verifies and prunes only** — it names anything missing and deletes
  anything unlisted. It must NEVER copy from `images`: those sources are
  pre-jn-style and copying them would silently undo the restyle.
  `collect_final_panels('dry')` previews without deleting anything.
- Keep `MANIFEST.txt` in sync with PAPER.md's "Paper panels in use" registry (same set).
- `paper/` is gitignored (PDFs are local-only), so the **manifest + collector .m + README are
  the tracked record**; the panel PDFs themselves live only on disk.

## Lab style repo (steinmetzlab-style), added 2026-11-05

Anna's lab-wide figure and writing style, `SteinmetzLab/steinmetzlab-style`, has three parts.
A Claude Code skill (enabled for this project in `.claude/settings.json`). A Python package
(`steinmetzlab_style`, installed editable in `brain_paper/.venv`). Data files (colormaps,
atlas). The clone is `C:\Users\aditya\Documents\projects\steinmetzlab-style` (hub `REPOS.md`
row, `push = pull`). Never edit or push it; feedback goes to Anna.
- **MATLAB bridge (`utils/sls_*`):** `sls_check(fig)` is the port of the lab's figure checks:
  run it after `jnAxesAll`, before export. `sls_cmap('diverging'|'diverging_dark')` and
  `sls_clim` give diverging maps. `sls_atlas` / `sls_draw_cortex` give Allen CCF dorsal outlines
  and the 52-target grid in mm from bregma. `sls_root` finds the clone.
- **Checking what ships:** `py -3 utils/sls_audit_pdf.py FIG.pdf [--png DIR]` runs the required
  checks on a finished PDF: type ≥ 5 pt, page ≤ 17.6 cm, overlaps, bad colormaps. Exporters
  can rescale type, so the PDF is the ground truth. `paper_final_mirror` runs both checks on
  every `PAPER_FINAL` panel via `sls_report` and prints any `[lab check]` problem. Audit every
  assembled JN/NC figure before it goes to Overleaf (NC: `--max-width-cm 18`).
- **Precedence.** This file's locked decisions win over the skill's lab defaults: condition
  colours, state windows, ΔF/F definitions, panel sizes (PAPER.md), the jn type spec, the
  PNG-by-default export rule, session labels ("Mouse N"), and `paper-writing/CLAUDE.md` for
  manuscript text (no AI rewrites of JN outside `\ai{...}`).
- **Always apply** the skill's *required* rules: perceptually linear colormaps, text ≥ the
  journal minimum, correct units, scale bars on images, nothing drawn past an axis end. Also
  apply its working loop for paper, talk and poster figures: an unanchored critique of the
  PNG, then an **Open scientific choices** list.
- Lab defaults that differ from ours (1 pt axis lines, ticks in, regular-weight axis labels,
  "Subject N") are open decisions for Aditya/Nick. Don't apply them to the paper unasked.

---

## Locked-in project decisions

These are final — do not question or re-derive unless the user explicitly reopens them.

### ΔF/F — TWO definitions, deliberately (user, 2026-10-02)
The impulse and controller analyses use **different ΔF/F definitions on purpose**. This is not
drift to be "unified"; do not reconcile them.
- **Impulse (Fig 2)** — `dF = F / mI(1) * 100`, a constant mean-image divisor
  (`load_experiments.m:221`). Offline, open-loop analysis: nothing is in feedback, so there is
  no causal constraint and the most stable denominator (the session mean image over the kernel
  ROI) is the right one. No online mean estimate is needed, so none is imposed.
- **Controller (Figs 3–5)** — `(F − F̄trailing) / F̄trailing * 100`, trailing window
  `w = d.params.horizon` = **1400 samples = exactly 40.0 s at 35 Hz**, identical across all 15
  sessions (`utils/dff_rolling.m`). The loop had to estimate the mean **online**, from past
  samples only. This window is **the controller's own horizon parameter**, so the analysis
  baseline is not an analysis choice at all — it is what the hardware actually used.
- **Why this is a strength, not an inconsistency:** the controller's ΔF/F *is* the signal the
  loop fed back on. Re-deriving it with a retrospective whole-session mean would characterise a
  signal the controller never saw. Report both definitions in Methods and say why they differ.
- Scale-invariance note: Fig-2's statistics are provably immune to a constant rescale (rank
  quartile binning + within-amplitude z-scored DV → measured 0.00e+00 change under ×1.7), which
  is why the two definitions can coexist without Fig 2 depending on the choice. Fig-4C is NOT
  immune — it regresses raw amplitudes — which is why its magnitudes moved. See RESEARCH 2026-10-02.

### State windows + band-power estimator — FINAL (user, 2026-10-02: "finalize -2 to +3 forever")
- **Fig 2 (impulse):** motion, rel δ (2–4 / 0.4–10 Hz) and abs δ (**2–4 Hz**) all over **[−1, 0) s**
  (35 samples, strictly pre-stim). An impulse is one instant; the question is the state it arrives in.
  Bin estimator (1 Hz grid, edges inclusive) in `imp_state_trialvar.m`.
- **Fig 4 (controller):** motion, rel δ (2–4 / 0.4–10 Hz) and abs δ (**log10 1–4 Hz**) all over
  **[−2, +3) s** (175 samples) via `utils/f4_state_window.m` ('peri'). Performance under state depends on
  activity before onset AND during stim to +3 s. Initial deviation = |ΔF/F(onset) − ref|.
  **Never use −1..+3 or a pre-only window for Fig 4** (pre-only kills the motion result — tested).
- **Fig 4 band power = `utils/f4_bandpow.m` 'continuous'** (zero-padded PSD, trapezoid between exact
  band edges). Native-bin summing made band edges depend on N: a one-sample window change moved the
  rel-δ controllability p 0.074 ↔ 0.009. Do not revert to 'bins' for Fig 4.
- Motion statistic = **mean of z-scored motion energy** (`utils/f4_motion_stat.m` 'mean'), not mean(z²).

### Data & sessions
- Controller (CL vs OL): **15 sessions from 4 mice** (m1–m15 in `load_sessions.m`): AL_0033 ×9, AL_0039 ×4, AL_0048 ×1, AL_0051 ×1. Impulse: AL_0041 ×2, AL_0033 ×1, AL_0048 ×1. Sine: AL_0048 ×3.
- **Session labels (user 2026-10-19):** paper Mouse 1 = AL_0033, 2 = AL_0039, 3 = AL_0048, 4 = AL_0051, 5 = AL_0041. A session = mouse number + a letter if that mouse has >1 session anywhere in the paper, letters in date order over ALL its sessions (e.g. m4 = Mouse 1e, impulse AL_0033 = 1b, Fig 3 example m10 = 2a). One registry: `utils/paper_session_label.m`; never letter within a panel. m-numbers are internal only, never in the manuscript.
- Reference level: `d.ref = −5` (percent ΔF/F), project-wide default
- **AL_0048** — dual-opsin bilateral mouse; excitatory left, inhibitory right; sessions tracked in `bilateral/load_bilateral.m`; reference polarity switchable (`REF_L`, `REF_R`)

### Impulse analysis
- Inhibition energy = mean ΔF/F over **0–200 ms** post-onset (`peak_mode = 3`), not peak trough
- Error bars: **95th-percentile bounds** (2.5th–97.5th percentile) on median plot; SEM on mean plot
- Stim detection: **mode 1** for AL_0033/AL_0039; **mode 2** (absolute index) for AL_0041
- TF fit currently on `selExp = 3` (AL_0033, 2025-01-29); sweep 1–3 poles, 0–2 zeros, 0–5 sample delay; AIC selection

### Controller / CL vs OL
- Error metric = **RMSE** (root-mean-squared error, sample-normalised, in %ΔF/F) — decided 2026-07-16, supersedes the old "MSE" naming. `controllerData.m` now stores `er_ncDfk`/`er_wcDfk` as `norm(seg-ref)/sqrt(numel(seg))` (was un-normalised `norm()` = ‖e‖₂ = RMSE·√N). Label every axis/caption "RMSE"; the theory cost in Methods stays a squared cost (√ is monotone → same minimiser). **All Fig-3 error panels are now RMSE** — the former MAE exception (`all_average_sessions`, `step_response.m` `fig_H`) was switched to RMSE on 2026-08-24 (user: "everything else has RMSE"); ⚠ note it now shares across-trial variance with panel 3F.
- RMSE window: **t = 0 s to +3 s** for trial RMSE analysis, **t = +1 s to +3 s** only for disturbance rejection in one panel, post-laser onset (skips inhibitory transient)
- Power spectra: **absolute (ΔF/F)² Hz⁻¹** only — no normalization, no z-scoring at any stage
- Motion exclusion: **none in the paper** (user 2026-10-16). `motThresh = 1.5` (z-scored motion) survives only as a script default; no paper analysis excludes or splits trials on it.
- Step response sessions: `custom_idx = [4 9 11]` (m4=AL_0033 2025-02-26, m9/m11=AL_0039)

### MPC (Fig 6) + VARX (Fig S5) — LOCKED (user, 2026-10-16: "MPC and varx is done and locked")
- VARX: z = [controlled site, 100 cortical spots], **L = Q = 35 (1 s) for cortex and laser**, **ridge λ = 100**
  (grid 5–35 frames × 10–10⁴ is flat; best 0.634 vs used 0.626 — user kept 100). Do not retune.
- **The controller's model never sees closed-loop data** (`MPCD_NOCL=1`, files tagged `_noCL`): static = spont + OL;
  sine = spont + OL/OL+p minus the test fold. The world model uses all data (it must reproduce the recordings).
  Panels (`ctrl_mpc_direct_panels`, `ctrl_mpc_sine_panels`) and `paper_stats_table.m` read the `_noCL` files; the
  untagged files are the old with-CL reference only.
- MPC: Hp = 35, rd = 0.1, box 0..u_max; static RMSE 1–3 s, sine 4 s window; sine compares CL+p vs MPC vs perfect only.
- Colours: **MPC purple, VARX pink** (forecasts light→dark in time). Fig S5 = `figures_final/varx.pdf`
  (A construction, B weight map, C forecasts, D validation grid, E R² vs lead); laser-response panel retired.

### Figure style
- Size: **6 cm W × 4 cm H** default; see PAPER.md for per-panel sizes
- Font (JNeurosci rule book, `paper/FIGURE_RULEBOOK.md` §3; `jnStyle` / `jnAxesAll`): Arial;
  axis labels and titles **7 pt bold**, tick labels **6 pt regular**, legend and annotations 6 pt;
  never below 5 pt. (The old "6 pt bold throughout" was paperStyle's, superseded by the rule book.)
- Line widths (rule book §4): axes 0.5 pt, mean = fit = 1.0 pt, individual trials 0.4 pt,
  ref 0.75 pt, error bars 0.5 pt
- Shading: ±std for single-session traces; ±SEM for cross-session means.
  Exception (Aditya 2026-11-30, Nick's review): Fig 2A shows ±1 SEM across trials on the lowest and highest
  amplitude only (`trace_overlay.m` `TO_BAND='sem'`), and its fit window is a bracket, not a band.
  Exception (Aditya 2026-12-02: "do sem instead of sd in 5C"): Fig 5C shows ±SEM across trials. 5D keeps ±SD.
- Legend: `ItemTokenSize [6 6]`
- Helper: `paperFig(w, h)` for figure creation; `paperStyle()` for style constants
- Export: `exportgraphics(..., 'ContentType', 'vector')` for line-art; 300 dpi PNG for heatmaps

### Manuscript
- **JN is the active draft (2026-11-02).** AI must not rewrite JN text outside `\ai{...}`, and while Nick's tracked changes or comments are open a GitHub → Overleaf pull carries figures only. See `paper-writing/CLAUDE.md`.
- Target style: Li & Lu et al. — active voice, results-first topic sentences, no equation refs in Results
- Local editing, two independent drafts (2026-10-29): JN = `C:\Users\aditya\Documents\projects\Closedloop_edit\` (arXiv, then JNeurosci); NC = `C:\Users\aditya\Documents\projects\Closedloop_nc\` (Nature Communications). Each has its own GitHub repo and Overleaf project; every manuscript request names one. See `paper-writing/CLAUDE.md`.
- Sync to Overleaf after editing

---

## Project layout

```
brain_paper/
  CLAUDE.md              ← this file (always loaded)
  TASKS.md               ← prioritized TODO (🔴/🟡/🟢)
  FINDINGS.md            ← question→result→claim bridge (analysis→paper)
  RESEARCH.md            ← append-only change log (grep only, never read full)
  MEETINGS.md            ← parsed meeting entries + open action items
  PAPER.md               ← figure registry + scientific claims
  impulse-analysis/
    CLAUDE.md            ← impulse context (~35 lines, load for impulse sessions)
  controller-analysis/
    CLAUDE.md            ← controller context (~35 lines, load for CL/OL sessions)
  paper-writing/
    CLAUDE.md            ← manuscript context (~35 lines, load for writing sessions)
  utils/                 ← project helpers + vendored deps
    npy-matlab/ Rigbox/ widefield/ Pipelines/  ← external deps — DO NOT MODIFY
    (everything else, e.g. cp_*.m, paperFig.m — project-owned, editable)
  paper/                 ← exported figures
  Closedloop_edit/       ← local LaTeX snapshot (sibling dir, not in repo)
```
