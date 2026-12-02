# Paper TODO List

---

## NOTE
- large deviation in impulse prediction never have heavy motion energy / motion affected dynamics produce predictable impulse responses

## Bold points (Aditya, 2026-10-30 — verbatim; the paper's headline claims)

- despite changing brain states and variability and claearly non-linear dynamics, a LTI assumption and linear feedback controller is enough to closely track activity to target and reduce trial-to trial variability; ie optogenetic stimulation works under variable brain states
- Using the internal model principle argument, we show that controller's tracking capacity is informative about brain states specialy motion and synchronicity.
   - this informs us that for desgining precise control what states are more amenable and what are not.
      - 
- the large portion of left over variability of the linear feedback is a predictable slow moving disturbance, as show by MPC stimulation


## Scientific Claims to Fix (require analysis before editing)

> ⚠ **The live results file is `results.tex`** — the `results_edit.tex` name was retired. Line numbers below
> predate that rename and are indicative only; grep for the claim text, not the line.

These claims have identified problems and must be revisited before submission.

- [ ] **Linearity claim too broad** (`results.tex`, linearity paragraph): The paper tests linearity using peak ΔF/F vs amplitude only. Wording was softened to "well approximated by a linear relationship" (2026-06-29), but the *range* over which proportionality holds is still unstated. **Now answerable:** `imp_tf_xsess.m` computes `gRatio = gFree/uA`, flat under LTI and falling where the response compresses — the AL_0033 Local dip already turns over above 3.7 V (−1.68 → −1.51 → −1.35). Replace "approximately linear" with a stated amplitude bound once that runs.

- [ ] **Step-response internal tension** (`results.tex` step paragraph, `discussion.tex` L13): Text says "remained within a bounded set... consistent with marginally stable oscillatory dynamics" but the LTI claim implies convergence to steady state. Rewritten 2026-06-29 with the integral-term motivation, but it still does **not** explicitly state that the 3 s window is too short to observe steady state. Confirm whether that caveat is wanted; one sentence if so.

- [x] **Variance-convergence paragraph** — CLOSED 2026-06-29. Now shows per-trial mean stationarity, not just shrinking variance (`results.tex`).

- [x] **"Stimulation onset did not affect variance" claim** — CLOSED 2026-06-29. Rewritten with the measured slopes: post-onset −0.57 ± 0.24 (ΔF/F)²/s vs near-zero pre-onset −0.04 ± 0.14 (n = 13 OL sessions); CL reduces variance further and more consistently.

- [ ] **"Three independent sessions" for linearity** (`results.tex`): n=3 is low given that Fig. 3 now uses **15** sessions. n=3 is stated; the **slope ± CI is still missing** and is blocked on `dose_response.m` emitting fit CIs (do not fabricate). ⚠ The 3 impulse sessions come from **2 mice** (AL_0041 e1/e2 are the same animal) — say so.

---

## Manuscript corrections (Closedloop_edit)

> Closed items retired 2026-08-10 — the full list of what was fixed lives in RESEARCH.md / TASKS.md ✅.
> Only OPEN items remain below. **`results_edit.tex` is retired → `results.tex`.**

### results.tex
- [x] 2026-06-29 — All typo/ref/`\aditya{}` items closed; Kp/Ki/Kr placeholders filled (Kr = 0.1, Kp = 0.07, Ki = 0.1); broken cross-refs resolved grep-clean.
- [ ] Three content `\todo` gaps remain: §pre-stim brain state, §low-freq spectral attribution, §contra→ipsi prediction — all blocked on analysis, see TASKS 🔴.
- [x] **Fig 3 cohort = 15 sessions / 4 mice** (2026-09-07 — user "add al48 al51 … all the way", reverses the earlier same-day "keep 13"). New-rig AL_0048/AL_0051 (m14/m15) now IN every Fig 3 panel (F–K regenerated at 15) and Fig 4. Panel 3K = `pooled_ol_cl_rmse_15sess.pdf`, blended/no-black (`PNM_NOHILITE`), CL<OL 14/15, p=1.2e-4. ⚠ Rig-comparability: the new mice are the weakest rejectors (AL_0048 ~tie).

### discussion.tex
- [x] 2026-06-29 — All typo/incomplete-sentence items closed.

### main.tex
- [x] 2026-06-29 — `\input{introduction}` uncommented.
- [ ] L62–67: Fill in real author names and department affiliations — **blocked on AL**.

### methods_edit.tex
- [x] 2026-06-29 — Label-format items closed; §gain_opt written with `fig:cost_landscape`.
- [ ] Add the **disturbance-rejection metric** paragraph — ⚠ **in energy-ratio units** `‖y_actual‖²/‖y_disturbance‖²` (1 = no work, <1 = controller gain), NOT ρ (Nick 2026-07-28). **ON AL APPROVAL.**
- [ ] Add `\label{sec:disturbance}` so the low-freq `\todo` ref resolves; delete orphan `methods.tex` / `introduction_temp.tex`.
- [ ] Add Chrimson spatial-spread citation (Nuo Li / Svoboda) — needs the exact paper from AL, not in `refs.bib`.
- [ ] State the **AL_0048 readout caveat** if that session backs any local-effect or actuator-TF claim: its inhibitory readout sits ~2.6 mm from the illumination, so its impulse response is that of a *connected* region, unlike AL_0033/AL_0041 where site and spot coincide.
- [ ] Confirm **AL_0034** is introduced at first mention (it appears only in the tuning methods figure; the session cohort names AL_0033/AL_0039/AL_0048/AL_0051).

---

## Figure Registry

---

### Paper story (figure-level) — updated 2026-07-29
- **Fig 1 — System architecture.** Widefield + opto interface, SVD readout, control-loop schematic.
- **Fig 2 — System properties.** Impulse response with **its LTI (TF) fit**; state dependence on the **raw average trial**. *(Residual/stim-only state-dependence CUT 2026-09-11 — see the layout note below.)*
- **Fig 3 — Controller results.** Closed-loop vs open-loop (single-session example + cross-session summary).
- **Fig 4 — Controller state dependence.** Three blocks, in order: (1) **trial-average state dependence** — pre-stim state (contra-derived Global level) → true trial outcome, OL steep vs CL flat (`ctrl_state_dependence.m`); (2) **error-contribution model** — per-trial RMSE regressed on **initial deviation**, **motion**, **relative δ power** (`cl_mse_factors.m` / `cl_rmse_factor_windows.m`); (3) **residual-based state dependence** — disturbance rejection **RR = ‖A−ref‖²/‖G‖²** (response energy over disturbance energy, G to zero; settled 1–3 s), reported as **φ = 1 − RR** (1 = perfect rejection, 0 = none), OL vs CL, plus the model-example decomposition on AL_0033_0415 (`controller-analysis/f4_disturb_rejection.m`; 2026-09-14 SELECTED build — supersedes the ρ / ER / SR generations below). Quartile-vs-motion/δ views: `f4_row2_quartiles.m`.
- **Fig 5 — Feedforward / preview model.** Single-session results on **s3** (dark-screen session) + **combined stats across s1/s2/s3** (total RMSE, total variance, phase lag).

> Moves vs prior plan: the **step LTI fit** (`ol_tf_trial_avg.pdf`, was panel 3K) moves to **Fig 2** to sit with the impulse TF fit. **Fig 5** primary session flips **s2 → s3** (the 2026-07-21 "s2 primary" note predates s3) and adds the 3 across-session panels from `sine_ff_across_sessions.m`.

---

### Paper panels in use
Panels that appear in Figure1–5.pdf. **Primary uniformity table — update size/format here whenever a panel changes.**
Figure total width = 17 cm. Font = 6 pt bold. Line widths: 1.5 pt mean, 1.2 pt fit, 0.4 pt individual trials.

| Panel | Fig | Source PDF | Size (cm W×H) | Format | Shading | Status |
|-------|-----|-----------|--------------|--------|---------|--------|
| 1A | Fig1 | paper/images/wfpath.pdf | — | — | — | external image |
| 1B | Fig1 | paper/images/schematic_optoephyswf (1).pdf | — | — | — | external image |
| 1C | Fig1 | paper/images/figure1/svd_frame_AL_0039_2025-04-19.pdf | — | vector | — | Fig 1 panels still come from `images/` |
| 1D | Fig1 | *(interface diagram — illustrator)* | — | — | — | external |
| 1E | Fig1 | *(control system — illustrator)* | — | — | — | external |
| 1F | Fig1 | *(latency image)* | — | — | — | **no generator in repo** — the 47 ms vs 80 ms conflict cannot be settled from here |

| 2A | Fig2 | paper/figures_final/panels/figure2/imp_single_AL_0041_2025-12-02_en2.pdf | 5 × 4 | vector | ±1 SD | **Mouse 1b (AL_0041 e2)**; `trace_overlay.m`. (A/B swapped 2026-10-12 to match the results.tex caption) |
| 2B | Fig2 | paper/figures_final/panels/figure2/imp_response.pdf | 5 × 4 | vector | SEM | dose-response; `dose_response.m` |
| 2C | Fig2 | paper/figures_final/panels/figure2/tf_cv_single_AL_0033.pdf | 5 × 4 | vector | — | held-out LTI fit, Mouse 2; `imp_tf_cv.m` CV_SINGLE. **Was filed as supplementary** |
| 2D | Fig2 | paper/figures_final/panels/figure2/tf_cv_2D_sidebar.pdf | 4.2 × 3.6 | vector | IQR | within-session generalization + held-out R² sidebar. **Supersedes `tf_cv_heldout_r2.pdf`**, which the registry still named |
| 2E | Fig2 | paper/figures_final/panels/figure2/tf_model_swap.pdf | 4.5 × 4 | vector | — | cross-session model-swap R² matrix |
| 2F | Fig2 | paper/figures_final/panels/figure2/tf_tau_forest.pdf | 5 × 4 | vector | 95% CI | response timescales, slow + fast τ |
| 2G | Fig2 | paper/figures_final/panels/figure2/imp_state_var_combined.pdf | 6.5 × 3.5 | vector | none: thin lines = 4 sessions, bold = equal-weight session mean (2026-10-10) | 3 tiles, shared axis: motion / rel 2–4 Hz / abs δ. **Supersedes the separate 2G scatter, 2J and 2K rows** (retired below) |

| 3A | Fig3 | paper/figures_final/panels/figure3/panel_A.pdf | 8.9 × 3.4 | vector | — | single trial OL\|CL; `analysisPlots_combined.m` |
| 3B | Fig3 | paper/figures_final/panels/figure3/panel_B.pdf | 8.9 × 3.4 | vector | ±1 SD | trial-averaged response OL\|CL, titled 2026-09-30. ⚠ **the assembled Figure3.pdf appears to carry panel_A here instead** |
| 3C | Fig3 | paper/figures_final/panels/figure3/panel_C.pdf | 8.9 × 3.0 | vector | ±1 SD | trial-averaged stimulation (grey); titled 2026-09-30 |
| 3D | Fig3 | paper/figures_final/panels/figure3/panel_D.pdf | 3.4 × 3.4 | vector | — | **single-session** variance across trials; y-axis matched to 3F 2026-09-30 |
| 3E | Fig3 | paper/figures_final/panels/figure3/panel_E.pdf | 3.4 × 3.4 | vector | — | per-trial RMSE half-violin, single session |
| 3F | Fig3 | paper/figures_final/panels/figure3/all_variance_sessions.pdf | 3.4 × 3.4 | vector | — | **cross-session** average variance; `variance_mse.m` fig_F. Title cut to 'Average across sessions' 2026-09-30 |
| 3G | Fig3 | paper/figures_final/panels/figure3/all_average_sessions.pdf | 3.4 × 3.4 | vector | — | cross-session RMSE over time; `step_response.m` fig_H. **Legend removed 2026-09-30** |
| 3H | Fig3 | paper/figures_final/panels/figure3/MSE_ratio_by_window.pdf | 3.7 × 2.7 (−20%, 2026-10-10) | vector | — | **CL/OL** **RMSE** ratio, 4 windows, log y, sessions as points + geo-mean ±95% CI (2026-10-15; stats `data/fig3_ratio_stats.mat`); `variance_mse.m` fig_G2r. **Was 3J**; filename still says MSE |
| 3I | Fig3 | paper/figures_final/panels/figure3/variance_ratio_by_window.pdf | 3.5 × 2.7 (−20%, 2026-10-10) | vector | — | **CL/OL** **variance** ratio, 4 windows, log y, sessions as points + geo-mean ±95% CI (2026-10-15); `variance_mse.m` fig_Fr. **Was 3I** (letter confirmed vs assembled Figure3.pdf 2026-10-12) |

| 4A | Fig4 | paper/figures_final/panels/figure4/f4_state_exemplars.pdf | 7.5 × 4.6 | vector | — | one CL trial per pre-stim state |
| 4B | Fig4 | paper/figures_final/panels/figure4/f4_1B_equation.pdf | 3.0 × 4.6 | vector | — | error-decomposition model |
| 4C | Fig4 | paper/figures_final/panels/figure4/f4_decomp_unique_sep.pdf | 6.5 × 4.6 | vector | — | unique R² per factor, by window ('sep' mode); SESSION-LEVEL since 2026-10-11 (adj R², mean ± SEM, 11 sessions) |
| 4D | Fig4 | paper/figures_final/panels/figure4/f4_row2_quartiles.pdf | 18 × 4.6 | vector | — | OL/CL vs quartile, 1×4 tiled row; P/R/A annotations (A = attenuation, added 2026-10-18; motion headline). **Supersedes the four standalone `f4_2A`–`f4_2D` panels** |
| 4d (NC) | Fig4 (NC only) | paper/figures_final/panels/figure4/f4_row2_quartiles_nc.pdf | 18 × 4.6 | vector | — | same data and stars as 4D; labels OL slope / CL slope / CL/OL, arrows = sign of each slope (2026-10-30; NC dropped P/R/A) |
| 4E | Fig4 | paper/figures_final/panels/figure4/f4_kernel_map.pdf | 5.0 × 4.6 | vector | — | contra→ipsi lasso kernel (JN 4F; ridge until 2026-11-22, L-2026-11-22-e) |
| 4F | Fig4 | paper/figures_final/panels/figure4/f4_agl.pdf | 5.0 × 4.6 | vector | — | A = G + L decomposition, lasso G (JN 4G; L-2026-11-22-e) |
| 4G | Fig4 | paper/figures_final/panels/figure4/f4_cl_reject_RR.pdf | 7.0 × 4.6 | vector | — | closed-loop disturbance rejection, lasso D (JN 4H; reads f4_cl_reject_lmm_lasso.mat, L-2026-11-22-e) |

| 5A | Fig5 | *(feedforward control system — illustrator)* | 6 × 4 | — | — | external; physical row 1 |
| 5B | Fig5 | paper/figures_final/panels/figure5/sine_5B_single_trial_AL_0048_2026-07-14_1.pdf | 11.4 × 3.5 | vector | — | one representative trial per mode |
| 5C | Fig5 | paper/figures_final/panels/figure5/sine_5C_trialavg_AL_0048_2026-07-14_1.pdf | 11.4 × 3.5 | vector | ±SEM (2026-12-02) | trial average |
| 5D | Fig5 | paper/figures_final/panels/figure5/sine_5D_trialavg_input_AL_0048_2026-07-14_1.pdf | 11.4 × 3.5 | vector | ±SD | trial-average laser command |
| 5E | Fig5 | paper/figures_final/panels/figure5/sine_5F_variance_AL_0048_2026-07-14_1.pdf | 5.2 × 4 | vector | — | across-trial variance. ⚠ letter ≠ filename |
| 5F | Fig5 | paper/figures_final/panels/figure5/sine_5E_rmse_time_AL_0048_2026-07-14_1.pdf | 5.2 × 4 | vector | ±SEM | RMSE over time. ⚠ letter ≠ filename |
| 5G | Fig5 | paper/figures_final/panels/figure5/sine_5G_rmse_violin_AL_0048_2026-07-14_1.pdf | 4.2 × 5.4 | vector | — | per-trial RMSE by mode |
| 5H | Fig5 | paper/figures_final/panels/figure5/sine_5H_phase_lag_AL_0048_2026-07-14_1.pdf | 4.2 × 5.4 | vector | — | 1 Hz phase lag |
| 5I | Fig5 | paper/figures_final/panels/figure5/sine_combined_rmse.pdf | 5.5 × 4.5 | vector | — | across-session RMSE; caption entry **I** of the combined `	extbf{I--K:}` block |
| 5J | Fig5 | paper/figures_final/panels/figure5/sine_combined_phase.pdf | 5.5 × 4.5 | vector | — | across-session phase lag; caption entry **J** of the combined `	extbf{I--K:}` block |
| 5K | Fig5 | paper/figures_final/panels/figure5/sine_combined_variance.pdf | 5.5 × 4.5 | vector | — | across-session variance; caption entry **K** of the combined `	extbf{I--K:}` block |

**Retired / superseded — kept for provenance, in no assembled figure:**

| Panel | Fig | Source PDF | Size (cm W×H) | Format | Shading | Status |
|-------|-----|-----------|--------------|--------|---------|--------|
| ~~2C-old~~ | ~~Fig2~~ | paper/images/figure2/tf_data_vs_model_AL_0033_2025-01-29_en1.pdf | 6 × 4 | vector | ±std | **SUPERSEDED 2026-08-24** by the CV 2C above. Was the single-session in-sample TF fit. |
| ~~2C-i~~ | ~~Fig2~~ | paper/images/figure2/tf_shape_across_sessions.pdf | 6 × 4 | vector | — | **SUPERSEDED 2026-08-24 by CV 2C** — this is the IN-SAMPLE shape overlay (still written by `imp_tf_run.m`; keep as the explore/diagnostic version, do NOT assemble). Peak-normalised h(t), measured solid / fit dashed. `utils/imp_tf_paper_fig.m` |
| TF-B | ~~Fig2~~ | paper/images/figure2/tf_tau_variability.pdf | 4 × 4 | vector | — | **RETIRED 2026-08-12** (user). Not drawn by default (`imp_tf_robust_fig` panels = {'A','D'}). Was: **between-session SD vs mean within-session SD**, with the ratio annotated + per-session dots. Ratio ≈1 ⇒ one shared τ; ≫1 ⇒ real inter-experiment variability (both publishable, different sentences) |
| TF-C | ~~Fig2~~ | paper/images/figure2/tf_tau_vs_amp.pdf | 5 × 4 | vector | — | **RETIRED 2026-08-12** (user). Was: τ from **per-amplitude refits**, one line per session. The panel that would actually break the design if it sloped — a session's controller can't be robust to its own plant moving with the command it sends. Flat = safe |
| 2D | ~~Fig2~~ | paper/images/figure2/step_response.pdf | 6 × 4 | image 300dpi | — | **RETIRED 2026-08-12** (user): "step response not needed". The raw OL step traces are replaced by the **TF fit to the OL trial-average across all 15 controller sessions** — see 2I. Rationale: the impulse and step responses are not the same measurement, so a raw step panel beside the impulse panels invites a comparison the data does not support; the defensible shared claim is that a low-order LTI model fits BOTH |
| ~~2G-old~~ | ~~Fig2~~ | paper/images/figure2/prevar_vs_dev_allamps_motexcl_AL_0033_2025-01-29_en1.pdf | 4 × 4 | vector | — | ⚠ **RETIRED 2026-08-12 — superseded by the 2G rebuild above.** Built on **pre-stim variance**, retracted 2026-07-01 as a signal-power confound. impulse-analysis/prestim_variance.m fig_pvm. User is resolving the confound question separately (2026-08-05) |
| 2H | ~~Fig2~~ | paper/images/figure2/prevar_heatmap_with_blockfit.pdf | 7 × 4 | vector | — | **RETIRED 2026-08-12** (user: "retire 2H"). Was: ⚠ **CONTESTED — same pre-stim-variance confound as 2G.** heatmap (freq×trial sorted by pre-stim var) + trial-rank + delta-power scatters; impulse-analysis/prestim_variance.m fig_pvs |
| ~~2I~~ → Supp | ~~Fig2~~ Supp | paper/images/figure2/ol_tf_trial_avg.pdf | 6 × 4 | vector | — | **MOVING TO SUPPLEMENTARY 2026-08-24** (user: "step response ... little to no use ... move to supplementary, though it is needed to justify the use of integral controller, need reframing"). The OL step LTI fit. ⚠ **PENDING**: (a) redirect the export path from `figure2/` → `supplementary/` in the generating script (`tf_fit.m`/`plottingScript.m` `fig_tf_paper`); (b) **reframe** — the panel's job is now to show the OL step's steady-state offset that motivates the **integral term** in the PI controller, not to sit as a co-equal fit beside the impulse. Part of the Fig-2 reframe. all 3 sessions, solid = OL trial mean, dashed = TF fit, np capped at 2 (R² 0.22/0.77/0.89) |

> **✅ Fig 5 FINALISED 2026-08-12 — artwork rebuilt by the user, registry now follows it.**
> Session is **s2 `2026-07-14/1`** (reverted from s3: s2's within-session OL-vs-CL is p=7.7e-4, s3's is n.s. p=0.36, so s2 is the only session where the single-session panels say anything). `SESSION_TAG='s2'` is the script default.
> **5G AND 5H are both restored** — together they are the single-session scalar column, with 5I/5J/5K the across-session counterparts. H-vs-J is example-vs-consistency, not duplication.
> ⚠ **The letter column above now follows the ASSEMBLED FIGURE, which does NOT match the filenames.** In the artwork **E = variance, F = RMSE** and **J = phase, K = variance**, while the files are still `sine_5E_rmse_time`, `sine_5F_variance`, `sine_combined_variance`, `sine_combined_phase`. Filenames were left alone deliberately — renaming would break the scripts and every RESEARCH entry. **Read the path, not the letter, when regenerating a panel.**
> ⚠ **In the manuscript this figure is numbered Figure 6**, not 5 — the `fig:figure5` LaTeX label resolves to "Figure 6". The label is retained; do not renumber it to match.

> **Superseded — Fig 5 session switch (2026-07-29).** Panels were moved to s3 (`2026-07-21/1`, dark screen) and 5G/5H dropped, on the reasoning that s3 is the clean illustrative session and the feedback claim should ride on combined 5I/5J. Reverted 2026-08-12: the artwork was never re-linked, and s2 is the only session where the single-session panel says anything.
| T-A | Methods fig:cost_landscape | paper/images/tuning/grid_cost_surface_AL_0033_0305.pdf | 6 × 5 | vector | — | gain_grid.m — PI gain-grid cost surface J(Kp,Ki), AL_0033 03-05 (PRIMARY: clean interior min ~0.05,0.1) |
| T-B | Methods fig:cost_landscape | paper/images/tuning/grid_cost_surface_AL_0034_1017.pdf | 6 × 5 | vector | — | gain_grid.m — same, AL_0034 10-17 — **dur=4 VARIANT**: this session ran a 4 s stim (vs 3 s elsewhere) so J is scored over [0 4] s (parameter-dependence exhibit). CROSS-MOUSE replication of low-cost basin. min J=30.2 at (Kp=0.3,Ki=0.02). CAVEAT: dur & mouse covary (10-17 is the only dur=4 AND only AL_0034 grid) → variant exhibit, not a clean dur-controlled comparison |
| T-C | Methods fig:cost_landscape | paper/images/tuning/autotune_convergence_both.pdf | 12 × 8 | vector | — | AUTO-TUNE convergence, BOTH mice side-by-side (AL_0033 03-17 + AL_0034 10-25 e1); accepted Kdata/Kval — (Kp,Ki) path + cost staircase (16.6→12.3 / 11.9→4.6). Singles also exported: `autotune_convergence_AL_0033_0317.pdf`, `..._AL_0034_1025e1.pdf` |

> **Fig 5 sine-wave (feedforward) section — AL_0048, right/inhibitory, 1 Hz sine, 4 s.** Source: `bilateral/sine_ff_paper_panels.m` (run after `bilateral/load_bilateral.m`). Design is **4-mode**, not OL-vs-CL binary: `ff_analysis_cond` 2=OL, 1=OL+preview, 3=CL, 0=CL+preview (rig "FF Analysis" button). Colour code (2026-07-23): **OL = red, OL+preview = orange, CL = blue, CL+preview = green**. Input command in each panel is **gray (solid, bold)** — context, not a compared quantity, so it never carries the mode colour (mode colour is reserved for the response).
> **Primary session = s2 `2026-07-14/1`** (2026-08-12, reverted from s3), suffix `AL_0048_2026-07-14_1`, `SESSION_TAG='s2'` is the script default. n per mode **[51 46 46 57]**. Sessions s1 `2026-07-01/6` and s3 `2026-07-21/1` are **not shown as single-session panels** but ARE the other two points in the combined 5I/5J/5K. ⚠ s2 caveats to keep in the caption: Ki=0 (s1 ran Ki=0.01), Kref 0.05, traj_amp 2, and ~2× the optical power of s1 (calib 07-09: 1.659 mW/V) — absolute RMSE is **not** comparable across sessions, only the within-session mode contrasts are.
>
> **Where each claim now lives — the split is deliberate:**
> - **(a) Feedback reduces tracking error → 5G (within-session) AND combined 5I/5J (across sessions).** Updated 2026-08-12 with the revert to s2: the single session now *does* carry it — s2 OL-vs-CL **p=1.1e-6** (medians 3.59 → 2.26; was p=7.7e-4, 3.82 → 2.80 on the old signal, 2026-10-28), which is why 5G is back in the figure. The generality claim still rides on **CL < OL in all 3 sessions**; cross-session OL vs CL **p=2.6e-9** (`sine_ff_across_sessions.m`, pooled per-trial, all trials; was 1.5e-4). ⚠ **Friedman across sessions p=0.042 at n=3 (was 0.060) — underpowered; do not overstate.** ⚠ Note s3 alone is n.s. (p=0.36) — do not write "significant in every session".
> - **(b) Preview cancels the plant's phase lag → 5C (illustration) + 5K (quantified).** Replicates in all three (rig signal, 2026-10-28): s2 OL 71°, OL+prev 16°, CL 46°, CL+prev 2° (preview lookahead 51°; = Fig 6's 71°); s1 66 / 9 / 55 / 15; s3 70 / 4 / 49 / −12. `previewT_steps=5` = **143 ms @35 Hz, close to the measured OL lag (71° ≈ 200 ms; OL→OL+p shift 55°)** — the lookahead is matched to the delay by design.
> - **(c) Preview does NOT reduce tracking error.** OL vs OL+prev **n.s. (p=0.088** pooled across sessions, was 0.49; p=0.32 on s2). Report preview as **lag cancellation, not error reduction**. The narrative is: **RMSE win = feedback; phase win = preview.**
> - **(d) CL+preview is NOT better than CL on error — only better than OL** (added 2026-08-12, guarding a framing that keeps resurfacing). s2 medians OL 3.59 / OL+p 3.58 / CL **2.26** / CL+p 3.00: OL-vs-CL+p **p=4.5e-4**, but CL-vs-CL+p p=0.041 *in CL's favour* (trial-level, not reported). The supportable sentence is "CL+preview is the only mode that is both below open-loop on error **and** lag-free"; its spread equals CL's (SD 1.01 vs CL 0.99 / OL 1.22 / OL+p 1.64; pooled 1.11 vs 1.12). ⚠ The old "tightest distribution" claim (SD 1.57) died with the signal switch on 2026-10-28. Do **not** write that preview improves closed-loop tracking.
>
> **⚠ Retired claims — do not resurrect:**
> - *"CL+preview is the only mode whose error falls within the trial"* — **false on BOTH sessions.** On s2, OL also falls (early→late OL −0.08, OL+p +0.09, CL +0.08, CL+p −0.34): the claim came from quoting CL+p's 4.01→3.67 without checking OL. On s3 it fails harder — OL falls most (−0.40). Removed 2026-07-29, re-confirmed dead against s2 on 2026-08-12.
> - *Preview's sign on error* — flipped between mean-MSE and mean-RMSE on s2 (outlier-dominated). Superseded by the rank test in (c).
>
> **Caveats (read before writing):** (i) Since 2026-10-28 the scored signal is the **rig's online 40 s trailing dF/F** (`states.csv`, `bilateral/sine_rig_dff.m`) on the rig's own row pairing, against −`reference_raw`, exactly as Fig 6 (`ctrl_mpc_sine_export`); s2 numbers equal Fig 6's. Before, it was the uncorrected blue-SVD F/meanImage trace with row kk on frame kk (≈10° less lag, larger variance). (ii) Onsets come from `traj_on` epochs, NOT `findStims` (whose `horizon` fallback puts them ~36 s early — RESEARCH 2026-07-15). (iii) **n = 3 sessions, one mouse (AL_0048), one hemisphere (right/inhibitory)** — Nick has asked for a water-restricted repeat before any stats claim. (iv) s3 pixel MUST be `pixel_R = [407 367]` (galvo sign-flip); see [[project_bilateral_sine_s3]]. Full detail: RESEARCH.md.

> Secondary-analysis "controller tuning" figure (gain grid + auto-tuning). **METHODS-ONLY** (AL 2026-06-29): lives as `fig:cost_landscape` in `methods_edit.tex` §gain_opt (A=grid 03-05, B=grid 10-17 cross-mouse, C=autotune both mice) — NO Results section / no main figure number.
> **Paper-ready panel set:** **Grid** — T-A cost surface AL_0033 03-05 + T-B AL_0034 10-17 (cross-mouse basin replication). **Auto-tune** — T-C convergence in BOTH mice side-by-side (cost descends monotonically → the model-free tuner works across mice). **Same-mouse link:** AL_0033 grid basin (T-A, ≈0.05,0.1) ≈ where AL_0033 autotune settles (T-C left, 0.068,0.064).
> **Methods/claims caveats (read before writing):** (a) cost = `mean(||y−ref||₂)` over t=0–3 s (per-session `cwin`; **T-B/10-17 uses [0 4] s** because it ran dur=4), y=`states.csv` (% ΔF/F, online kernel-mean), ref=−5; (b) autotune = greedy zero-order, accept-if-cost-lowered; show trajectories from accepted `Kdata`/`Kval`, NOT `input_params` (which logs rejected probes); (c) only 03-17 (+10-25 e1) are valid convergence demos — 12-19 had a dead online cost (random walk), 10-25 e2 stuck at (0,0); (d) grid↔autotune comparisons are SAME-MOUSE only; (e) the rig autotune cost/annealing was fixed 2026-06-29 (StLab_Rainier) for FUTURE runs — recorded sessions predate it. Full detail: FINDINGS.md + controller-tuning/CLAUDE.md.

---

### Supplementary figures in use (2026-10-05)

S1-S3 are single Illustrator assemblies, same rule as Figure1-5: assemble from the
panels in `paper/figures_final/panels/`, never stitch `\includegraphics` in LaTeX.
Source of truth for the panel set is `paper/figures_final/MANIFEST.txt`.

| Supp | Assembly | Panels | Producer |
|------|----------|--------|----------|
| S1 | `figures_final/S1.pdf` (17.6 x 3.65 cm) | A suppressed area; B nine spatial maps + cbar; C batch variance; D OL variance evolution | `imp_spatial_panels.m`; `step_response.m`; `variance_mse.m` |
| S2 | `figures_final/S2.pdf` (17.6 x 3.89 cm) | A cost surface; B accepted gain path; C online cost; D per-node trial averages | `controller-tuning/tune_supp_panels.m` |
| S3 | `figures_final/S3.pdf` (17.6 x 8.41 cm) | A session exemplars (11 x 4); B rel+abs; C abs only; D rel only | `f4_state_exemplars_supp.m`; `f4_error_decomp.m` |
| S4 single-trial RR (2026-10-09) | **TABLED 2026-10-10** (not in paper; float commented out in `supplementary.tex`); panels in `panels/supp_reject/` (4 x 11.15 x 5.33 cm) | A-C one analysed session per mouse (AL_0033 0226, AL_0039 0420, AL_0048 0729); D AL_0051 0729, excluded by the standing-offset rule. Each: 2 rows OL/CL x 3 trials at RR percentiles 10/50/90 | `controller-analysis/f4_supp_reject_trials.m` |
| S-MPC (2026-10-07) | not assembled yet; panels in `panels/supp_mpc/` | a QP; b plant fit; c-i CL replay (single trial, avg, command, variance, RMSE violin, variance/RMSE ratios); j preview window; k forecast skill; l MPC by forecaster; m,n uncertainty sweep; o λ vs error. Held: smooth tradeoff, λ roughness, qb sweep | `controller-analysis/ctrl_mpc_{equation_panel,plant_fig,fig3style,preview_sweep,forecaster_fig,uncertainty_sweep,lambda_uncertainty}.m` (simulation → descriptive only) |
| S-state quartiles (2026-10-16) — **IN PAPER** (`fig:state_quartile`, renders as Figure S2; cited from Fig 2G caption, Results and Methods) | not assembled yet → `images/supplementary/S_state_quartile.pdf`; float in `supplementary.tex` has the `\includegraphics` commented out; panels in `panels/supp_state_quartile/` (12 x 3.6 x 2.8 cm + legend) | rows motion / rel δ / abs δ; columns A RMS per quartile per session (+control), B stim/control ratio, C trial-error boxes (D error variance DROPPED 2026-10-16); right column = per-mouse raster strips (sq_*_rmice, second-highest amplitude). Tiles 2.4 x 2.3 cm canvas (3.07 cm exported), strip 8.2 cm. Tests: Q4 vs mean(Q1–3) one-sample t on 4 session log ratios; BF per session | `impulse-analysis/imp_state_quartile_supp.m` (reads `data/fig2g_state_stats.mat`) |
| ~~S-state rasters (2026-10-12)~~ — **RETIRED 2026-10-16 as a standalone panel; the pooled strip was later replaced (2026-10-16) by per-mouse strips `sq_<mot|dpr|dpa>_rmice.pdf` + `sq_rmice_cbar_act/dev` (one amplitude per mouse = second-highest; Activity −0.2..0.49 s ±5 % ΔF/F, |Deviation| 0..5 % ΔF/F; `imp_state_raster_peramp.m`)**. Before that it was folded into Fig S2 as per-state vector strips `panels/supp_state_quartile/sq_<mot|dpr|dpa>_raster.pdf` (+ `sq_raster_cbar`, `sq_pooled_header`, `sq_divider`); standalone PNG deleted from the pull folder | `figures_final/S_state_raster.png` (copy beside S1–S5) + `panels/supplementary/supp_state_raster.png` (7.4 x 13.8 cm, 300 dpi); not in `supplementary.tex` | 3 states (motion / rel δ / abs δ) x {activity, deviation from amplitude mean, no-stim control}, all 0–0.5 s; 1516 trials pooled, sorted by within-session state percentile, quartile lines; ΔF/F ÷ session RMS L2 error, shared ±3 scale | `impulse-analysis/imp_state_raster_supp.m` (after `imp_state_trialvar`, STV_DV='l2') |
| S-MPC direct (2026-10-09) → manuscript **Fig. S5** (`fig:mpc_direct`) | **FINAL** `figures_final/S5.pdf` + `S5.ai` (user 2026-10-10) → `Closedloop_edit/images/supplementary/S_mpc.pdf`; the earlier `figures_final/S4.pdf/.ai` is a superseded draft of this figure; panels `panels/supp_mpc/` (`mpcd_*`), A problem, B schematic, C example, D trial avg, E RMSE, F variance, G prediction, H λ | direct-prediction MPC (VARX predicts the signal, no disturbance proxy, λ 0.1, PI = recorded CL): optimisation problem; one-step schematic (trial 79); example trials 23 + 79; trial average; variance; per-trial RMSE (MPC/PI 0.65, perfect 0.22, 108/108); prediction R² (VARX vs AR vs naive); λ demo | `controller-analysis/ctrl_mpc_direct_panels.m` ← `mpc_direct.py`, `mpc_varx_embed.py` (simulation → descriptive only) |
| S-best fixed input (2026-10-20, review M1) → `fig:best_fixed` | **assembled** `figures_final/OLbest.pdf` + `OLbest.ai` (17.6 x 3.83 cm, user 2026-10-20); panels in `panels/supp_best_fixed/` (4 x 4.0 x 3.4 cm, one row at 17.6 cm) | A laser command in the median-c* session 1d (OL as run / best fixed / CL mean ± SD; user: commands, not ΔF/F averages); B, C per-session trial RMSE 0-1 s and 1-3 s; D mean CL command vs best fixed input (x OL command) | `controller-analysis/ctrl_best_fixed_ol.m` [BFO-SUPP] |
| S-seed FC (2026-10-20), figure TBD (user decides) | not assembled; panel `panels/supp_seedfc/seedfc_group.pdf` (17.6 x 5.0 cm) | one row OL, one row CL, sessions m2–m13: map of r_base − r_stim (site-seed noise correlation with a 61-node grid; brown–white–teal) + per-session OL vs CL scatter (CL +0.154, 12/12; OL −0.011; p = 0.0005) | `controller-analysis/ctrl_seed_fc_group.m` |

S4 was DROPPED (user, 2026-10-05: "s4 and its content not needed") -- the batch-mean
stationarity figure and the Methods passage it supported are both gone from the paper.
`step_response.m` still produces it; it is simply not a paper figure any more.
S2 is deliberately ONE mouse (AL_0033): grid 2025-03-05,
auto-tune 2025-03-17 - different sessions, same animal, which is what makes the
agreement a cross-check. The AL_0034 grid panel was cut (see RESEARCH 2026-10-05).

### 🔍 Figure 2 reconciliation (2026-08-12) — registry vs disk vs current science

The Fig-2 story (line 61) has three blocks. Their panel coverage is **very uneven**, and the
state-dependence block has three overlapping generations of panels for one claim.

| Block | Story promise | Registered panels | Verdict |
|---|---|---|---|
| **1. Response + LTI** | impulse + step, with TF fits | 2A, 2B, 2C, 2C-i, TF-A…TF-D, 2D, 2E, 2I | **Complete and over-supplied** — **11** panels for one block. 2C is marked "superseded by 2C-i/2C-ii", but **2C-ii is referenced and never defined**; either register it or drop the reference. TF-A…TF-D are a 4-panel τ suite that no layout has room for; pick 1–2. |
| **2. State dep. of the raw average trial** | pre-stim state → trial-to-trial variability | 2F, 2G, 2H, **2J, 2K** | **Three generations, one claim.** See below. |
| **3. State dep. of the residual (stim-only) activity** | Actual = Global + Local, Local's state dependence | **NONE** | **Empty.** Every residual panel in this registry belongs to **Fig 4** (4C + supp). The Fig-2 residual model (`utils/f2_model.m`) is still **UNAPPROVED** (2026-08-12) — no detector locked, ridge untouched. Either a Fig-2 residual panel gets built or line 61's third clause is a promise the figure does not keep. |

**Block 2 — the three generations, and which one survives:**

| Gen | Panels | Metric | Status |
|---|---|---|---|
| 1 (2026-06) | **2F** motion scatter | signed Peak dev vs motion, pooled, with a *fit line* | **Superseded by 2J.** The fit line tests a LOCATION effect, and we established (2026-08-11) that the signed deviation has essentially no directional component — the effect is entirely in the SPREAD. So 2F's r is measuring the thing that is not happening. Keep at most as a raw-data view; do not quote its r. |
| 2 (2026-05/06) | **2G** prevar scatter, **2H** prevar heatmap | pre-stim variance vs deviation | **Retracted 2026-07-01** as a signal-power confound (PreVar ≈ var(y); abs δ partials to −0.000 on power). Already flagged CONTESTED in the table. 2K is the power-corrected successor. |
| 3 (2026-08-12) | **2J** motion quartiles, **2K** rel-δ quartiles | SD of deviation per state quartile, bootstrap CI | **Current.** Correct test (scale, not location), stim-free control available, session-stratified ρ, 4 sessions. |

**Recommended Block-2 cut: 2J + 2K only** — one positive (motion tightens the response) and one honest
negative (rel δ does not, beyond what it does to ongoing signal). That is the whole defensible claim.
2F/2G/2H then move to supplementary or `_archive`, and 2G/2H stop being CONTESTED-but-still-listed.

**Asset hygiene in `paper/images/figure2/` (audit 2026-08-12):** 27 PDFs, **16 registered → 11 orphans**,
plus ~55 PNGs that the asset policy says belong in `paper/explore/` (a folder that **does not exist yet**).
Orphans: `Figure2_extra.pdf` (an assembly inside a panel folder), `imp_response_cb`, `step_response_cb`,
`imp_motion_devscatter_all_sessions_{cperr,cperr_cb,peakdev}`, `prevar_vs_dev_allamps_*` (3 variants),
`prevar_vs_predictionerror_blocks`.

> ⚠ **The `_cperr` tag is false.** `prevar_vs_dev_allamps_motexcl_AL_0033_2025-01-29_en1.pdf` and its
> `_cperr` twin are both **exactly 23807 bytes** — identical content under two names. `cp_err` is never
> produced anywhere in the repo, so `motion_analysis.m` / `prestim_variance.m` silently fall back to
> `Peak_imp_dev` while labelling the axis "Prediction error" and tagging the file `_cperr`. Any figure
> or caption built on a `_cperr` asset is mislabelled. Either wire `contra_prediction.m` so `imp.cp_err`
> exists, or delete the option and the assets.

### ▦ Fig 2 — physical layout (2026-08-17, user)

> **RESIDUAL ROW CUT 2026-09-11 (user, for arXiv fast-pace):** row 4 (residual / stim-only
> Actual=Global+Local state-dependence) is DROPPED from the paper. It never had a figure, `f2_model.m`
> was never approved, the pooled state-dep p swung with tuning choices, and the Tier-1 reviewer
> objections (hemodynamic confound, n=1, "Local is a modeling residual") were unresolved — the weakest,
> most exposed part of the paper. **Fig 2 is now 3 rows.** The residual/state-dependence claim is not
> in the paper; the impulse LTI fit + raw-trial state dependence carry Fig 2. Tools built for it
> (`f2_tuner.m`, `f2_affected_gui.m`, `f2_affected_detect.m`, `f2_model.m`) stay on disk, unused by the
> manuscript. The `results.tex` §contra→ipsi-prediction stub (L130) and §pre-stim-brain-state stub
> (L64–68) collapse to the raw-trial motion/rel-δ result. Ignore "row 4"/"residual analysis" below.

> **DROPPED 2026-09-08 (user: "step response doesn't add anything"):** the entire step-response
> demonstration is out of Fig 2 — both the old 3-session **2D** (`step_response.pdf`) AND the
> 15-session **2I** (`ol_tf_trial_avg.pdf`, OL trial-avg + LTI fit). The impulse response (2A/2B/2C-i)
> now carries the linearity/LTI claim alone. In the manuscript: old panel **E → relabeled D**;
> section-opening LTI sentence is impulse-only; step-response body paragraph removed (variance-slope
> result kept). Loose ends flagged in results.tex `\todo`: integral-term motivation (was step-derived),
> Methods "Step response protocol" trim (variance part stays), and the n=13-vs-15 variance-slope
> mismatch. Ignore every "2I"/"step input"/"OL average + LTI fit" row below — they are superseded by
> this note. `tf_fit.m`/`step_response.m` scripts stay (step_response.m still makes Fig 3G).

Rows 1–2 are the fits, each split **75% impulse data / 25% step input**; row 3 is state dependence
of the trial average. **(Row 4 residual analysis CUT 2026-09-11 — see note above.)**

| Row | col 1 | col 2 | col 3 | col 4 |
|---|---|---|---|---|
| **1** — fits, measured response | 2A traces | 2B dose–response | 2C-i h(t) measured vs fit | **2I** OL average + LTI fit |
| **2** — fits, model across sessions | TF-A τ per session | TF-D model swap | *open* | **2E** onset variance |
| **3** — state dep. of trial average | 2F | 2J | 2G | 2K |
| ~~**4** — residual analysis~~ | ~~*cut 2026-09-11*~~ | | | |

**The 75/25 split resolves to a plain 4-column grid.** 75% of the width over 3 panels is within a
hair of 25% over 1, so all four columns are the same width and the step-input column lines up with
column 4 of rows 3–4. One grid to build against, not two — the split is expressed by the gutter
between columns 3 and 4, not by different panel sizes.

**Panel size is now a constant, not a per-script literal.** `paperStyle()` carries
`PS.pageW = 18.0` (matches Fig 3, whose paired panels are 8.9 cm), `PS.f2gap = 0.4`, and derives
`PS.f2w = 4.20`, `PS.f2h = 3.6`. Every Fig-2 script calls `paperFig(PS.f2w, PS.f2h)`; changing the
page width is one edit. Scripts wired 2026-08-17: `trace_overlay.m`, `dose_response.m`,
`utils/imp_tf_paper_fig.m`, `utils/imp_tf_robust_fig.m` (A and D), `imp_state_trialvar_fig.m`
(2J/2K/2G only — the exploratory panels stay 6×4), `impulse-analysis/motion_analysis.m`,
`controller-analysis/variance_mse.m`, `controller-analysis/tf_fit.m`.

⚠ **Type does not shrink with the panel.** 6 pt is absolute, so at 4.2 cm it takes ~43% more of the
panel width than it did at 6 cm. Re-exporting is not sufficient — each panel needs its labels,
ticks and legend re-checked at the new size. 2I is checked and holds. Not yet checked: 2J, 2K, 2G,
TF-D, 2E.

**Remaining hole:**
1. ~~Row 4 has no panels.~~ **RESOLVED 2026-09-11 — row 4 (residual) cut; Fig 2 is 3 rows.**
2. **Row 2 column 3 is open.** TF-P is the obvious filler but it overlaps TF-A and the standing
   decision is to ship only one of the two. The alternative is 2 wider panels in row 2's impulse block.

### ✂ Fig 2 — agreed cut and running order (2026-08-12, user)

| # | Panel | What it shows | State |
|---|---|---|---|
| 1 | 2A | single-session impulse traces | rerun for 4 sessions |
| 2 | 2B | dose-response | rerun for 4 sessions |
| 3 | 2C-i | h(t) across sessions, measured vs LTI fit | **colour + legend fixed**, rerun |
| 4 | TF-A | τ forest, **now slow AND fast pole**, log axis, s1…sN | **rebuilt**, rerun |
| 5 | TF-D | cross-session model swap, s1…sN ticks | **relabelled**, rerun |
| 6 | 2I | **TF fit to OL trial-average, all 15 controller sessions** | **to build** |
| 7 | 2E | OL onset variance, **same 15 sessions as 2I** | **to rebuild** |
| 8 | 2F | motion vs deviation scatter, interleaved draw order | **fixed**, rerun |
| 9 | 2J | SD of deviation by motion quartile | rerun (text removed) |
| 10 | 2G | \|dev\| vs rel-δ, per session | **new**, to run |
| 11 | 2K | SD of deviation by rel-δ quartile | rerun (text removed) |

**Retired in this pass:** TF-B, TF-C, 2D, 2H, old 2G. **Still empty:** the residual/stim-only block —
see the reconciliation table above; nothing in this cut addresses it.

**Ordering logic:** 1–5 are "what the system does and that a linear model captures it" on the impulse
side; 6–7 carry the same claim onto the controller's own OL data, which is what licenses using an LTI
design later; 8–11 are state dependence, positive first (motion) then the negative (rel δ), with the
per-session scatter sitting between its own two summary panels so a reader meets the raw data before
the second quartile curve.

**Colour convention, now enforced in `paperStyle`:** session *k* is the same shade in every Fig-2 panel,
because `PS.sessColor(k)` indexes a ramp anchored at `PS.NSESS = 4`. The old `PS.sessGrad(n)` resampled
per panel, so session 1 in a 3-session panel was not session 1's colour in a 4-session panel. Session
identity is a **figure-level key** — declare it once in the caption, not in a legend inside every panel.

**Panel size audit (2026-08-12) — every Fig-2 PDF is SMALLER than its declared size.** MediaBox read
from all 16 registered files; declared = the `paperFig(w,h)` canvas, actual = the PDF page:

| Panel | Declared | Actual (cm) | | Panel | Declared | Actual (cm) |
|---|---|---|---|---|---|---|
| 2A | 5 × 4 | 4.34 × 3.60 | | 2E | 6 × 4 | 5.57 × 3.88 |
| 2B | 5 × 4 | 4.55 × 3.35 | | 2F | 4 × 4 | 4.02 × 3.92 |
| 2C | 6 × 4 | 5.43 × 3.85 | | 2G | 4 × 4 | 3.74 × 3.92 |
| 2C-i | 6 × 4 | 5.64 × 3.92 | | 2H | 7 × 4 | 6.84 × 4.02 |
| TF-A | 4 × 4 | 3.88 × 3.85 | | 2I | 6 × 4 | 5.15 × 3.60 |
| TF-B | 4 × 4 | 3.77 × 3.92 | | 2J | 6 × 4 | 5.47 × 3.81 |
| TF-C | 5 × 4 | 4.62 × 4.09 | | 2K | 6 × 4 | 5.47 × 3.77 |
| TF-D | 4.5 × 4 | 4.27 × 3.25 | | | | |

**Cause, verified:** `exportgraphics(...,'ContentType','vector')` crops to the content bounding box, not
the figure canvas. Test on a fresh `paperFig(6,4)`: default → **5.54 × 3.88**, `'Padding','figure'` →
**6.03 × 3.99**. The crop amount depends on tick-label and axis-label length, so it differs per panel.

**What it costs:** (a) this table's Size column does not describe the files — it describes the canvas;
(b) the seven nominally-6 cm panels span **5.15–5.86 cm**, so they cannot be aligned or column-matched by
width; (c) **anyone who rescales a panel to hit its declared size silently changes the font size** — 2I
scaled 5.15 → 6 cm turns 6 pt into 6.99 pt, against a project standard of 6 pt bold throughout. Placing
at 100% keeps fonts correct and is the only safe handling of the current files.

**Fix (not applied — needs a decision):** add `'Padding','figure'` to `paperExport`'s vector branch
(supported in R2025b). That makes every PDF exactly its declared size and the font problem disappears.
But it re-exports **every locked panel in the paper**, and the content shifts inside the page, so
Illustrator placements must be re-checked rather than blind-relinked.

---

### 🗂 Figure asset policy — **PDF means locked** (adopted 2026-08-10)

The one rule: **a `.pdf` under `paper/images/figureN/` is a panel that is locked in and linked by an
Illustrator file. Nothing else may be a PDF there.** Exploratory output, variants, sweeps, per-session
diagnostics and dead panels are PNG, and they live outside the figure folders. If you are unsure whether
a panel is locked, it is not — export PNG.

| Location | Contains | Format | Rule |
|---|---|---|---|
| `paper/images/figureN/` | **only** the panels listed in "Paper panels in use" | PDF (vector) or 300 dpi PNG for heatmaps | one file per panel, **no session suffix, no `_cb`/`_z`/metric variants, no duplicates** |
| `paper/images/*.ai` + assembled `FigureN.pdf` | Illustrator assemblies + their exports | — | assemblies live one level ABOVE the panel folders, never inside them |
| `paper/explore/<topic>/` | everything else — sweeps, diagnostics, rejected panels, per-session variants | **PNG only** | free-for-all; never linked by Illustrator |
| `paper/_archive/` | superseded assets, path-preserved | as-was | move here, never delete — an Illustrator relink can find them at the mirrored path |

**Why it matters right now:** `paper/` root holds **stale May copies** of `panel_A–E`, `step_response`,
`imp_response`, `ol_tf_trial_avg`, `all_MSE_sessions`, `tf_data_vs_model_*` and `svd_frame_*` whose live
versions in `images/figureN/` are from July/August. A relink or a manual grab from the root silently pulls
a three-month-old panel into the figure. This is the `paper_root` CWD-dependence bug (TASKS) made visible.

**Current violations (audit 2026-08-10, `paper/images/`):**

| Folder | PDFs | Verdict |
|---|---|---|
| `figure4/` | **54** | **Graveyard.** 30 are the *old Fig-5 sine panels* (`sine_4A–4F`, `sine_panel_A–F`, both retired sessions) superseded by `figure5/sine_5*`. 18 are the exploratory `factor_*`/`claim*` grid incl. `_z` variants. `wb_*` are unassigned. **Zero of the actual planned 4A–4E exist.** |
| `figure5/` | 19 | Holds **both** the retired 07-14 AND current 07-21 panels for 5B–5H, plus dropped 5G/5H, plus `Figure4.ai`/`Figure4.pdf`/`Figure5.pdf` assemblies sitting inside a panel folder |
| `figure2/` | 19 | 8 are in use; the rest are `_cb`, `_cperr`, `_peakdev` metric variants and `prevar_*` alternates |
| `figure3/` | 12 | Cleanest — 11 in use + one assembly (`Figure3_extra.pdf`) |
| `predictor_saga/` | 0 (51 PNG) | Correct format, wrong place — this is `explore/` material |
| `paper/` root | **61 PDF + 179 PNG** | Pre-reorg dumping ground + stale duplicates of live panels |

**Decluttering, in order of payoff:**
1. **Kill the root duplicates first** — highest risk, lowest effort. Nothing should export to `paper/` root.
2. **Fix the export-path bug at the source** so it cannot recur: anchor `paper_root` to
   `fileparts(mfilename('fullpath'))`, not to a CWD-dependent `exist()` probe (TASKS, found 2026-07-17).
3. **Empty `figure4/`** into `_archive/` — it is 100% dead or exploratory, and its name now collides with
   the state-dependence figure that will need the folder.
4. **One session per figure folder.** Drop the `_<mouse>_<date>_<exp>` suffix on locked panels; the session
   is recorded in this table and in the caption. Suffixes exist to let two sessions coexist — which is
   exactly the ambiguity that put the wrong session in the Fig 5 caption for three weeks.
5. **Variants (`_cb`, `_z`, `_cperr`, `_peakdev`) are PNG in `explore/`**, never PDF beside the panel.
   Exception: the colourblind set, once adopted, *replaces* the panel rather than sitting next to it.
6. **Make `paperExport` enforce it** — one helper that takes a panel ID, refuses to write a PDF for an ID
   not in the "Paper panels in use" table, and sends everything else to `explore/` as PNG. The registry
   then cannot drift from the folder, because the folder is generated from the registry.

---

### All generated figures (reference log)
All MATLAB-exported figures, including those not yet assigned to a paper panel. Add new figures here as they are created.

#### utils/analysisPlots_combined.m  (called from plottingScript.m, single session)

| Var | Size (cm W×H) | Export path | Format | Notes |
|-----|--------------|-------------|--------|-------|
| fig_A | 8.9 × 4 | paper/images/figure3/panel_A.pdf | vector | Single trial example OL\|CL |
| fig_B | 8.9 × 4 | paper/images/figure3/panel_B.pdf | vector | All trials + average OL\|CL; shading=±std |
| fig_C | 8.9 × 3 | paper/images/figure3/panel_C.pdf | vector | Average inputs OL\|CL |
| fig_D | 8.9 × 3.5 | paper/images/figure3/panel_D.pdf | vector | Variance over time; shading=±std |
| fig_E | 8.9 × 3 | paper/images/figure3/panel_E.pdf | vector | MSE half-violin |

#### variance_mse.m

| Var | Size (cm W×H) | Export path | Format | Active? | Notes |
|-----|--------------|-------------|--------|---------|-------|
| fig_Fr | 5 × 4 | paper/images/figure3/variance_ratio_by_window.pdf | vector | yes | OL/CL variance ratio by window (pre/stim/post); Wilcoxon stars *** on stim; **paper panel 3I** |
| fig_G2r | 5 × 4 | paper/images/figure3/MSE_ratio_by_window.pdf | vector | yes | OL/CL RMS MSE ratio — 4 windows: Pre / 0–1 s / 1–3 s / Post; **paper panel 3J** |

#### plottingScript.m

| Var | Size (cm W×H) | Export path | Format | Active? | Notes |
|-----|--------------|-------------|--------|---------|-------|
| fig_F | 3 × 3.5 | paper/images/figure3/all_variance_sessions.pdf | vector | yes | Cross-session variance trace (paper panel 3F) |
| fig_G | 8 × 4 | paper/images/figure3/all_MSE_sessions.pdf | image 300dpi | yes | Cross-session MSE violin (paper panel 3H) |
| fig_G2a | 8 × 5 | paper/MSE_window_comparison.pdf | vector | **commented** | Trial-avg trace OL vs CL (replaced violins) |
| fig_G2b | nC×5 × nR×4 | paper/MSE_vs_trial_number.png | image 300dpi | yes | Windowed RMS MSE vs trial# |
| fig_H | 3 × 4 | paper/images/figure3/all_average_sessions.pdf | vector | yes | Per-session faint + bold mean |
| fig (step) | auto | paper/images/figure2/step_response.pdf | image 300dpi | yes | OL step response, sessions [4 9 11] |
| fig (spont) | 15 × 10 | paper/spont_variance.png | image 300dpi | yes | Bootstrap variance convergence |
| figC | auto | paper/motion_mse_combined.png | image 300dpi | yes | Motion vs MSE pooled scatter |
| fig_I | nSess×11.4 × nRows×8.9 | paper/freq_heatmap_sessions.png | image 300dpi | yes | Per-session spectral heatmap |
| fig_J | 25.4 × 15.2 | paper/freq_heatmap_combined.png | image 300dpi | yes | All-session pooled heatmap (MSE sort) |
| fig_J2 | 25.4 × 15.2 | paper/freq_heatmap_motionclean.png | image 300dpi | yes | J, motion-clean |
| fig_K1 | 25.4 × 15.2 | paper/freq_heatmap_prestimvar.png | image 300dpi | yes | Pre-stim var sort heatmap — **log color scale** (updated 2026-05-29) |
| fig_K1_1f | 25.4 × 15.2 | paper/freq_heatmap_prestimvar_1f.png | image 300dpi | yes | K1 with 1/f correction (power ÷ f per band), log scale — companion to K1 |
| fig_K2 | 6 × 4 | paper/prestimvar_mse.png | image 300dpi | yes | Pre-stim var vs MSE scatter |
| fig_K1m | 25.4 × 15.2 | paper/freq_heatmap_prestimvar_motclean.png | image 300dpi | yes | K1 motion-clean |
| fig_K2m | 6 × 4 | paper/prestimvar_mse_motclean.png | image 300dpi | yes | K2 motion-clean |
| fig_K1w | 25.4 × 15.2 | paper/freq_heatmap_pretrial_var.png | image 300dpi | yes | Pre+trial var sort heatmap |
| fig_K2w | 6 × 4 | paper/pretrial_var_mse.png | image 300dpi | yes | Pre+trial var vs MSE scatter |
| fig_wb | 12 × 8 | *(no export)* | — | no export | Widebrain ARX 4-panel — pending R²_spont > 0.3 |
| fig_tf_paper | 12 × 4 | paper/images/figure3/ol_tf_trial_avg.pdf | vector | yes | OL trial avg + TF pred, -1 to stimend+1 s; shading=±std; scalebar on panel 1 only |
| fig_ov | 6 × 4 | paper/images/figure2/onset_variance_slope.pdf | vector | yes | OL variance trace + pre/post slope lines; gray, red stim xlines |
| fig_K1z/K2z | 25.4×15.2 / 8×5 | paper/freq_heatmap_prestimvar_zscore* | mixed | **commented** | Z-scored spectrum heatmap + quintile bars |
| fig_K1zm/K2zm | 25.4×15.2 / 8×5 | paper/..._motclean* | mixed | **commented** | K1z/K2z motion-clean |

#### Impulse_mouseDataAnalysis_all.m  (per-session, filename = `*_mn_td_enN.pdf`)

| Var | Size (cm W×H) | Export path pattern | Active? | Notes |
|-----|--------------|---------------------|---------|-------|
| fig_A | 6 × 4 | paper/images/figure2/tf_data_vs_model_*.pdf | yes | TF fit: data vs model |
| fig_B | 4 × 4 | paper/images/figure2/tf_loao_*.pdf | yes | LOAO cross-validation |
| fig_mh | nAmp×3 × 4 | paper/motion_heatmap_*.pdf | yes | Motion-sorted trial heatmap |
| fig_mt | 6 × 4 | paper/motion_trace_*.pdf | yes | Motion trace per amp |
| fig_md | 6 × 6 | paper/motion_dev_*.pdf | yes | Signed deviation vs motion |
| fig_mv | 6 × 4 | paper/images/figure2/imp_motion_devscatter_*.pdf | yes | Motion z-score vs \|Peak dev\| — paper panel 2F (single session) |
| fig_mvp | 6 × 4 | paper/images/figure2/imp_motion_devscatter_all_sessions.pdf | yes | Motion z-score vs \|Peak dev\| — all sessions pooled; paper panel 2F-pool |
| fig_na | 12 × 6 | paper/amplitude_all_*.pdf | yes | All-amp trial responses |
| fig_ns | 8 × 6 | paper/amplitude_sorted_*.pdf | yes | Amplitude-sorted heatmap |
| fig_nq | 6 × 4 | paper/amplitude_quartile_*.pdf | yes | Amplitude quartile summary |
| fig_pvp | 6 × 6 | paper/pretrial_var_pred_*.pdf | yes | Pre-trial variance vs prediction error |
| fig_poster | 18 × 6 | paper/poster_brainstate_*.pdf | yes | Brain-state poster panel |
| fig_sp | 12 × 4 | paper/spatial_spread_*.png | image 300dpi | yes | Spatial spread of response |

#### widebrain_arx.m  (widebrain / contralateral prediction — **figure assignment TBD**)
> Previously labelled "Fig 4". Fig 4 is now **state-dependence** (2026-07-17), so these panels
> need a home: fold into Fig 4, move to supplementary, or take their own number. Files still
> sit in `paper/images/figure4/`.

| Var | Size (cm W×H) | Export path | Format | Active? | Notes |
|-----|--------------|-------------|--------|---------|-------|
| fig_wb1 | 16 × 5 | paper/images/figure4/wb_pink_4panel.pdf | vector | yes | ARX pink prediction: 4 panels (OL/CL trace, residual, R²) |
| fig_wb4 | 12 × 4 | paper/images/figure4/wb_three_layers.pdf | vector | yes | Three-layer contralateral prediction (pink/orange/red) |
| fig_wb5 | 6 × 4 | paper/images/figure4/wb_mpc_gap.png | image 300dpi | yes | WB-5 MSE gap (CL vs OL residuals) |
| fig_spat | auto | paper/images/figure4/wb_spat_traces.png | image 300dpi | yes | Spatial spread of contralateral signal |

#### controller-analysis/motion_analysis.m  (candidate Fig 4 panels — state-dependence)

| Var | Size (cm W×H) | Export path | Format | Active? | Notes |
|-----|--------------|-------------|--------|---------|-------|
| fig_ps_mse | 6 × 4 | paper/images/figure4/prestim_dev_vs_mse.pdf | vector | ⚠ **no — circular** | x = \|dFk(t=0)−ref\| lies *inside* the y RMSE window (0–3 s); slope guaranteed by autocorrelation. Audited 2026-07-21. Do not promote to a panel. |
| figQp | 6 × 4 | paper/images/figure4/motion_quartile_combined.pdf | vector | yes | Motion quartile RMSE summary (pooled sessions). **Only power-independent state regressor in the old candidate set.** Window is −2→+3 s (not purely pre-stim). |

#### Uniformity checklist
- [ ] Font: 6 pt bold throughout — audit `impulse-analysis/tf_fit.m` and `impulse-analysis/dose_response.m`
- [x] Shading convention confirmed: ±std single-session (panels A–D, fig_tf_paper); ±SEM cross-session (fig_F, fig_H)
- [x] Line widths: enforced via `paperStyle()` in all paper panel scripts
- [x] Scalebars: `shortCornerAxes_plot` LineWidth=1.5, LabelGap=0.05, FontSize=6, FontWeight='bold' — fixed in fig_F (variance_mse.m) and step figure (step_response.m)
- [x] Legend `ItemTokenSize = [6 6]` — fixed in analysisPlots_combined panel A, variance_mse fig_G2v, step_response spont figure
- [ ] Export: `exportgraphics(...,'ContentType','vector')` for all line-art; 300 dpi PNG for heatmaps
- [ ] fig_wb: needs exportgraphics added once ARX R²_spont > 0.3 confirmed
- [x] K-figures (prestim_variance.m): all raw `figure()` → `paperFig()` (K1/K1_1f/K2: 25.4×15.2/6×4; K1z/K1m/K1zm/K1w: 25.4×15.2; K2z/K2zm: 8×5; K2m/K2w: 6×4; interactive K2i/K2iw left unchanged)
- [x] Spectral figures (spectral_mse_sort.m): fig_I/J/J2 raw `figure()` → `paperFig()`
- [x] fig_G2a/G2b/G2v (variance_mse.m): all raw `figure()` → `paperFig()`; G2a mean LineWidth 2→1.5
- [ ] dose_response.m: legend `FontWeight` added; `lgd_m.ItemTokenSize` fixed; text annotations FontSize 5/7→6; `shortCornerAxes_plot` LW fixed; `print()` replaced with `exportgraphics(...,'ContentType','vector')`; paths updated to dynamic detection matching tf_fit.m pattern — **re-run to regenerate panel 2B**

---

## Unification Plan

Two helpers, two responsibilities:

**`paperFig(w, h)`** — already exists. Creates figure with correct cm units, PaperSize, PaperPosition. Use everywhere a new paper figure is created. `analysisPlots_combined.m` currently uses raw `figure()` which loses PaperSize — switch it to `paperFig`.

**`paperStyle()`** — new. Returns a struct of style constants. Call at the top of any script or utility that draws paper axes. Orthogonal to figure creation so it works inside utility functions like `analysisPlots_combined.m` that receive axes rather than create figures.

```matlab
% paperStyle.m
function PS = paperStyle()
PS.lw_mean   = 1.5;   % mean trace
PS.lw_fit    = 1.2;   % TF fit / prediction
PS.lw_trial  = 0.4;   % individual trials
PS.lw_ref    = 1.0;   % dashed reference line
PS.lw_inp    = 0.75;  % input/laser trace
PS.lw_zero   = 0.5;   % zero baseline
PS.fs        = 6;     % font size (pt)
PS.fw        = 'bold';
PS.fa        = 0.2;   % FaceAlpha for ±std ribbon
PS.sca_lw    = 1.5;   % shortCornerAxes LineWidth
PS.sca_gap   = 0.05;  % shortCornerAxes LabelGap
end
```

### Implementation order

| Step | File | Change | Size |
|------|------|--------|------|
| 1 | `utils/paperStyle.m` | Create new helper | tiny |
| 2 | `utils/analysisPlots_combined.m` | Switch `figure()` → `paperFig`; fix `PW=8` → `PW=8.9`; adopt `PS` constants | small |
| 3 | `Impulse_mouseDataAnalysis_all.m` | Adopt `PS` constants; fix font sizes (5/7/8/9/10 → 6 bold) | medium |
| 4 | `plottingScript.m` | Adopt `PS` constants in paper panel sections; add `LabelGap` to `shortCornerAxes_plot` calls | small |

### Shading convention (decide before implementing)
- **Single-session traces** (panels A–D, fig_tf_paper): ±std — already correct
- **Cross-session means** (fig_F variance trace, fig_H avg trace): currently unknown — audit before touching


### Figure layouts
Sizes are **MATLAB export sizes** (W × H cm). Illustrator scales all panels in a row to a
uniform height, so widths scale proportionally. `[ext]` = Illustrator/external. `?` = not yet set.
To resize a panel: change the numbers. To move a panel: cut/paste the token to a different row.
Run `checkLayout(widths, heights, total, gap, label)` in MATLAB to verify any row fits.

**Notation:**  `Label(W×H)`  ·  space = side-by-side  ·  new line = new row  ·  `/` = stacked in same column

---

#### Fig 1  [total=17  gap=0.3]
```
row1:  1A(?×?)[ext]  1B(?×?)[ext]  1C(?×?)[ext]  1D(?×?)[ext]
row2:  1E(?×?)[ext]  1F(?×?)[ext]
```

---

#### Fig 2  [total=17  gap=0.3]
```
row1:  Text(1.2×4)  2A(5×4)   2B(5×4)   2C(6×4)
row2:  Text(1.2×4)  2D(6×4)   2E(6×4)
row3:              2F(4×4)   2G(4×4)   2H(7×4)
```
Fit checks (last computed, gap=0.3 cm):
- row1: text(1.2)+2A(5)+2B(5)+2C(6) + 3×0.3 = **18.1/17** ✗ (−1.1 overflow → shrink 2A/2B/2C: try 4.5×4 each → 1.2+4.5+4.5+6+0.9=17.1 ✓)
- row2: text(1.2)+2D(6)+2E(6) + 2×0.3 = **14.1/17** ✓ (+2.9)
- row3 @H=4: 2F(4)+2G(4)+2H(7) + 2×0.3 = **15.6/17** ✓ (+1.4)

---

#### Fig 3  [total=17  col-gap=0.3  inner-gap=0.3]
Two-column layout: col1 fixed at 8.9 cm, col2 = 17 − 8.9 − 0.3 = **7.8 cm**
```
section1:
  col1[8.9]:  3A(8.9×4)  /  3B(8.9×4)  /  3C(8.9×3)
  col2[7.8]:
    row1:  3D(3×3.5)  3E(3×3)
    row2:  3F(3×3.5)  3G(3×4)
    row3:  3H(7.8×4)

section2:
  row1:  3I(5×4)  3J(5×4)  3K(5×4)
```
> **3K = the 15-session pooled RMSE panel** (`pooled_ol_cl_rmse_15sess.pdf`, new-rig included/blended 2026-09-07), NOT the old step-TF fit —
> that moved to Fig 2 as **2I** on 2026-07-23. Section 2 is now the three cross-session summary panels.
Fit checks (last computed, gap=0.3):
- col2 row1 @H=3.5: D(3→3.00) E(3→3.50) + 0.3 = **6.8/7.8** ✓ (+1.0)
- col2 row2 @H=4.0: F(3→3.43) G(3→3.00) + 0.3 = **6.7/7.8** ✓ (+1.1)
- col2 row3: H(7.8) = **7.8/7.8** ✓ (exact fit — updated from 8×4)
- col1 heights: 4+4+3 + 2×0.3 = **11.6 cm** total
- Row height match: row1 A=4 vs D/E=3.5 (⚠ 0.5 cm gap) · row2 B=4 vs F/G=4 ✓ · row3 C=3 vs H=4 (⚠ 1.0 cm gap)
- section2 row1: 5+5+5 + 2×0.3 = **15.6/17** ✓ (+1.4) — updated 2026-08-10 for 3K

---

#### Fig 4  [total=17  gap=0.3]
**Closed-loop feedback rejects a state-dependent disturbance carried by the contralateral hemisphere.**
Restructured 2026-07-29 into **three ordered blocks**, coarse → mechanistic:
> **Block 1 — trial-average state dependence** (`ctrl_state_dependence.m`, Stage 5): the pre-stim
> state (stim-blind contra-derived Global level `s_lvl`) predicts the *true* trial outcome (absolute
> Actual over 1→dur s, `o_act`). OL slope steep, CL slope flat → the controller decouples the outcome
> from ongoing brain state. This is the coarse, whole-trial version of the story.
> **Block 2 — error-contribution model** (`cl_mse_factors.m` / `cl_rmse_factor_windows.m`): per-trial
> RMSE regressed on **initial deviation + motion energy + relative δ power**; ΔR² waterfall /
> standardized coefficients show which state factors drive residual error.
> **Block 3 — residual state dependence** (`internal_model_principle.m`): the fine-grained mechanism —
> Actual = Global + Local decomposition; disturbance rejection = **energy ratio ER = ‖A−ref‖²/‖G−ref‖²
> over the settled 1–3 s window** (HEADLINE, user 2026-09-13; 1 = no work, <1 = controller gain), with
> the fluctuation-only sensitivity **SR = ‖A−⟨A⟩‖²/‖G−⟨G⟩‖²** (settled) as robustness. Cross-session
> (n=13): ER OL 0.233 → CL 0.099, signrank p=4.9e-4, 12/13; SR CL 0.927 vs 1 p=0.027, paired p=0.068.
> ER/SR classified by motion & 2–4 Hz quartiles (`[IMP-STATE-QUARTILE]`). ⚠ ρ = ‖A−ref‖/‖G‖ retired as
> the reported metric (its zero-referenced denominator made the LEVEL uninterpretable); ER settled per
> the Methods energy-ratio plan (Nick 2026-07-28).
>
> ⭐ **SUPERSEDED 2026-09-14 (user SELECTED build).** Row-3 metric is now **RR = ‖A−ref‖²/‖G‖²**
> (response energy over disturbance energy, **G referenced to ZERO** — user: disturbance = global minus
> zero, response = response minus reference), settled 1–3 s, **ridge** predictor. On the settled window
> **RR == ρ²**, so it is the same family as the retired ρ but reported as an energy ratio. The ER (G→ref)
> and SR (fluctuation) generations above are NOT what ships. **Permanent script:
> `controller-analysis/f4_disturb_rejection.m`** (promotes the 2026-09-11 scratchpad panels; metric folded
> into `imp_reject_core.m` as `R.rr_*`). Exemplar = **AL_0033_0415_e2** (most stim-blind). Panels →
> `paper/images/figure4/`: `f4_disturb_ol_response`, `f4_disturb_cl_response`, `f4_decomp_schematic`,
> `f4_disturb_pertrial` (NEW per-trial RR scatter), `f4_disturb_rejection_paired`. **Cross-session (n=13):
> RR med OL 1.20 → CL 0.77, CL<OL 12/13, signrank p=4.9e-4.** Exemplar: RR med OL 3.12 → CL 0.93, ranksum
> p=4.0e-7. **REPORTED as rejection fraction φ = 1 − RR** (1 = perfect, 0 = none, <0 = amplification;
> user 2026-09-14): per-session **median OL −0.20 → CL +0.23, CL>OL 12/13, p=4.9e-4** (identical stats,
> monotone); CL rejects (φ>0) in 11/13 vs 5/13 OL. Per-session paired panel = φ (linear, up=better);
> per-trial exemplar scatter stays **RR (log)** because per-trial φ is unbounded below.
>
> ⭐ **Fig-4 4-BLOCK STORY (user 2026-09-15).** (1) exemplar trials for the 4 states; (2) error
> decomposition `controller-analysis/f4_error_decomp.m` — unique + combined R², 4 factors (init-dev,
> motion, rel 2-4 Hz, abs δ), both windows (0-1/1-3 s), pooled + per-session. **MAIN = rel-only δ**
> (locked 2026-09-15): init-dev 0.38→0.03, motion ≈0 (rejected), rel 2-4 Hz 0.09→0.12; abs-only and
> both are supplementary options (abs inflates settled R² to 0.30 but is the magnitude confound; both
> shows rel/abs collinearity r=0.53). δ-profile check: `f4_delta_candidates.m`. (3) Q1-Q4 quartiles per
> state, session-aware LMM (Block-3 above). (4) contra model = disturbance rejection (φ) + prediction:
> **contra→ipsi KERNEL MAP `controller-analysis/f4_kernel_map.m`** (ridge weights per contra pixel on the
> brain, ipsi target marked; weights DISTRIBUTED across the contra hemisphere — supports the shared-network
> disturbance reading) replaces the abstract 3×3 grid cue on `f4_decomp_schematic`.
>
> ⭐ **Block-4 build (2026-09-18).** MAIN-TEXT panel = **`controller-analysis/f4_contra_model.m`** — composite
> row: (a) stim-site linear predictor kernel weights on the real mean brain (clipped to the drawn ROI via
> `utils/ctrl_brain_mask`, background = mean SVD image via `utils/ctrl_mean_img`), (b) deploy Actual vs Global,
> gap = Local = A−G, R²_te=0.75 annotated, (c) per-session φ=1−RR OL→CL (median −0.20→+0.23, CL>OL 12/13,
> signrank p=4.9e-4). SUPPLEMENT / methods = **`controller-analysis/f4_model_explainer.m`** — 3-step "how it
> works" (Learn on laser-off frames → Regularize with stim-blind λ [real ridge path: catch-leak↓, spont R²
> held; + eigenvalue-retention inset: ridge keeps high-variance shared modes, shrinks the low-variance
> stim-leak tail] → Decompose A=G+L). `f4_contra_schematic.m` = compact standalone decomposition (superseded
> by f4_contra_model panel b for main text; kept as an alternative). Mechanism note: Global negates the stim
> because it is built from the OTHER hemisphere (local input not reproducible) and ridge shrinks the
> small-eigenvalue directions the stim signature occupies; λ set from laser-off catch windows (never a stim
> trial). Residual leak ~7% → Local is a mild UNDER-estimate of the controller effect (conservative).
>
> ⭐ **Rejection metric LOCKED = 1 − ER, SETTLED 1–3 s (2026-09-19, user: "using the contra model is
> the whole point" + "lock 1-ER on 1-3s").** ER = ‖A−ref‖² / ‖G−ref‖² (BOTH referenced to ref), the
> locked 1–3 s window (`Q.er_ol = er_ol_rej`), per-session median. Bounded: do-nothing A==G → 0, perfect
> A==ref → 1 (all 13 sessions × both conditions land in [0,1]); OL never "worse than nothing". **Replaces
> φ=1−RR** (RR=‖A−ref‖²/‖G‖², zero-referenced denominator), whose per-session OL ran to −6.3 — a
> normalization artefact, not amplification. **CACHE REBUILT 2026-09-19** (was stale 2026-08-13 → 0–3 s;
> fresh run on the settled window). Session-wise (n=13): **median OL 0.77 → CL 0.90, CL>OL 12/13, signrank
> p=4.9e-4**; lone non-rejector AL_0048 (ER 0.233→0.243). Single source `imp_reject_core.rejER_ol/cl`.
> Alternatives considered + REJECTED: (a) **SR** = ‖A−⟨A⟩‖²/‖G−⟨G⟩‖² (mean-removed fluctuation) — n.s.
> (OL 2.5%→CL 7.3%, 10/13, p=0.068) and NOT bounded (5 OL sessions amplify), because the stim disturbance
> is a MEAN excursion SR discards; code labels it robustness, ER headline. (b) CL-vs-OL raw-ipsi ratio —
> bounded but drops the contra model (≈ Fig-3 RMSE). Comparison fig: `f4_reject_metric_compare.m`.
> Panels: `f4_contra_model.m` (c), `f4_disturb_rejection.m` (panel 5 → `f4_disturb_rejection_paired`).

> **Panel plan.** Currently **single-session (m4 = AL_0033 2025-02-26)** + exploratory styling → these
> are *drafts*; production panels await the **Stage 1→2 cross-session sweep** (automated affected
> detector, C2) + `paperFig`/`paperStyle`.
>
> **⭐ LETTERING LOCKED 2026-09-24 (A–H).** Reading order = error decomposition → state-quartile
> benefits → contra-model mechanism (moved to the END). Old contra-level "Panel A"
> (`ctrl_state_dependence.m` trial-average Global-level plot) is **DROPPED** from Fig 4. Letters are
> added in Illustrator; source panel set = `figures_final/MANIFEST.txt [figure4]` (single source of truth).
>
> | Panel | Block | Content | Source |
> |---|---|---|---|
> | 4A | 2 | Error decomposition: unique R² of init-deviation / motion / rel-2–4 Hz / abs-2–4 Hz for per-trial RMSE, resolved by window (early 0–1 s, settled 1–3 s) + state exemplar trials | `f4_decomp_unique_sep.m` → `f4_decomp_unique_sep.pdf` + `f4_state_exemplars.pdf` |
> | 4B | 3 | Rejection benefit (OL−CL RMSE gap) vs **init-dev** quartile; flat (LMM cond×state interaction p=0.56 n.s.; overall gap p<1e-17) | `f4_2A_initdev.pdf` (`f4_row2_quartiles.m`) |
> | 4C | 3 | Rejection benefit vs **motion-energy** quartile | `f4_2B_motion.pdf` (`f4_row2_quartiles.m`) |
> | 4D | 3 | Rejection benefit vs **rel 2–4 Hz** quartile; narrows at high power (interaction p=0.014) | `f4_2C_delta.pdf` (`f4_row2_quartiles.m`) |
> | 4E | 3 | Rejection benefit vs **abs 2–4 Hz** quartile (completeness; tracks signal amplitude) | `f4_2D_absdelta.pdf` (`f4_row2_quartiles.m`) |
> | 4F | 1 | Contra→ipsi kernel: ridge weights mapping contralateral pixels onto ipsilateral readout (representative session) | `f4_contra_model.pdf` (kernel sub-panel) |
> | 4G | 3 | Decomposition A = Global (contra-predicted disturbance) + Local (L = A−G), trial average (representative session) | `f4_contra_model.pdf` (decomp sub-panel) / `f4_disturb_rejection.m` |
> | 4H | 3 | Disturbance rejection φ = 1−RR, RR = ‖A−r‖²/‖G‖² (settled 1–3 s, G→own baseline) OL vs CL; median −0.22→+0.23, 12/13 sess, signrank p=4.9e-4 | `f4_contra_model.pdf` (φ sub-panel) / `imp_reject_across_sessions.m` |
> | (supp) | — | Predictor validity: contra→ipsi CV-R² (Global vs Global+Local) + pre-stim control; distributed contra co-suppression (proves Global = shared-network disturbance) | `[IMP-PROOF-FIG]` (a) · `stim_network_coupling.m` `[SNC]` |
>
> **State definitions are IDENTICAL across all three blocks** (they inherit `cl_rmse_factor_windows.m`):
> motion = mean z-motion² over −2 s→trial-end; δ = **relative** 2–4 Hz power (bandpow 2-4 / 0.4-10)
> over −2 s→stim-end. Block-3 outcome classified = **1–3 s rejection ρ only**. Cross-session inference
> (to build): per-session Spearman r_s(state, outcome), signrank across sessions, OL-vs-CL paired — via
> `imp_build_session` + `imp_reject_core` + `imp_state_across_sessions.m` (mirrors
> `imp_reject_across_sessions.m`); block-1 slopes via the `ctrl_state_dependence` bootstrap across sessions.

##### Fig 4 **Part 2 — disturbance rejection, resolved in frequency** · SUPPLEMENTARY pending approval (2026-08-13)
> **Framing (settled 2026-08-13, user).** The disturbance is taken to be interactions arriving from
> other cortical regions, which for this purpose is **external** to the controlled site — so the
> Internal Model Principle applies in its ordinary form and the "not an exosystem" objection does
> not need pre-empting in the text.
>
> **The argument.** The loop is PI — an integrator *is* an internal model of a constant — driving
> the opto actuator, holding a fixed reference. It contains no oscillatory mode, so it holds no
> model of any delta-band component. Francis–Wonham then predicts near-perfect rejection of DC and
> none in the delta band; Bode's integral adds that the low-frequency suppression must be **paid
> for** by amplification somewhere. Part 1 already showed the payment (CL error rises with 2–4 Hz
> power while OL error falls); Part 2 measures it.
>
> | Panel | File (`figure4/supp/`) | Content | Result |
> |---|---|---|---|
> | P2-a | `f4supp_sensitivity.png` | **S(f) = T_CL/T_OL**, the empirical sensitivity — what feedback changed | 1–2 Hz **0.936** (n.s. p=0.11) → 2–4 Hz **1.089** (p=0.021, 10/13) → 4–10 Hz **1.131** (p=0.0024, 11/13). Crossover ≈ 2 Hz |
> | P2-b | `f4supp_dc_offset.png` | Steady-state offset from ref (2–3 s), OL vs CL — the integrator's own claim | OL **+1.38** → CL **+0.38** %ΔF/F, p=0.008, smaller in **12/13** |
> | sheet | `f4supp_sensitivity_sheet.png` | Six-panel review sheet incl. all three controls | — |
>
> **Controls (all pass; sheet panels d, e, c).** [SENS-NULL] the same estimator on the matched
> pre-stim window, laser off in both conditions, is **flat at 1** (1.016 / 1.026 / 0.995) — the
> ratio-of-ratios is not an estimator artifact. [SENS-DIST] OL and CL disturbance spectra overlie,
> so the disturbance cancels in the ratio. [SENS-LEAK] the stim-locked (leak) component is only
> **1–3% of disturbance power above 1 Hz** — the Global's leak is slow, so the ≥1 Hz restriction
> removes it; no deflate bound needed.
>
> **Band.** 1–10 Hz. Below 1 Hz a 3 s window holds under 3 cycles and is out of scope by decision.
> ⚠ Above ~8 Hz disturbance power has fallen ~3 decades and both T curves shoot up, so the 4–10 Hz
> row partly rides on a noise-dominated top end — **quote 2–4 Hz as the claim**, treat 4–10 Hz as
> supporting.
>
> **Not built yet:** predicted-vs-measured S(f), i.e. 1/(1+C(f)P(f)) from the Fig-2 plant TF and
> the real Kp/Ki overlaid on the measured curve. This is the panel that would close Fig 2 → Fig 4
> with nothing fitted in between. Blocked: per-session gains are not in the session structs, they
> live in the controller-tuning rig config.

##### Fig 4 **Part 1 — error decomposition** · LOCKED 2026-08-13
> ⚠ **Naming.** "Part 1" (the term used in RESEARCH and in conversation) is **Block 2 / panel 4B**
> in the block numbering above. It is the *what is the residual CL error made of* strand, not the
> trial-average state-dependence strand. Both names refer to the same five panels below.
>
> **The claim.** The composition of the closed-loop error **turns over between windows**. In the
> transient (0–1 s) the error is essentially where the trial started; by the settled window (1–3 s)
> initial deviation is gone and relative 2–4 Hz power is nearly all of what remains. Motion owns
> none of it in either window. So the error feedback cannot remove is not transient leftovers — it
> is a different quantity, tied to ongoing 2–4 Hz activity.
>
> **RMSE IS NEVER Z-SCORED** anywhere in Part 1 (rule set 2026-08-13). It is a positive quantity in
> %ΔF/F and the spread *across* sessions is real — some sessions simply track worse — so dividing
> each session by its own SD discards exactly the variability these panels are about. All slopes
> below are raw %ΔF/F per unit factor. (Unique R² is scale-invariant, so P1-a is numerically the
> same either way; the paired-slope panels are not, and they changed.)
>
> | Panel | File (`paper/images/figure4/`) | Content | Source | Stat |
> |---|---|---|---|---|
> | P1-a | `f4p1_error_decomp.png` | **The decomposition itself** — unique R² per factor × window, 95% bootstrap CI | `cl_factor_decomp_panel.m` | init-dev 0.381→0.029 (13×), rel 2–4 Hz 0.089→0.122; R²_full 0.41/0.13; 613 trials / 11 sessions |
> | P1-b | `factor_slope_initdev.png` | Init-dev: Early-vs-Late paired slope (within CL) — "transient only" | `cl_factor_slope_panels.m` | Early +0.275 / Late +0.042, signrank **p=6.1e-5 \*\*\***, n=15 |
> | P1-c | `factor_slope_motion.png` | Motion: OL-vs-CL paired slope — decoupling | `cl_factor_slope_panels.m` | OL +0.652 / CL −0.016, **p=0.0020 \*\***, n=11 |
> | P1-d | `factor_slope_delta24.png` | Relative 2–4 Hz: OL-vs-CL paired slope — the hard-to-control band | `cl_factor_slope_panels.m` | OL −0.474 / CL +0.847, **p=0.0067 \*\***, n=15 |
> | P1-e | `factor_slope_delta12.png` | Relative 1–2 Hz: same test — **specificity null control** | `cl_factor_slope_panels.m` | OL −0.408 / CL +0.061, p=0.76 n.s., n=15 |
>
> **Cross-session confirmation for P1-d** (`cl_factor_claim_panels.m`): mixed-effects
> `rmse ~ rel24 + (1+rel24|session) + (1|animal)`, **852 trials / 15 sessions / 4 animals** —
> standardized rel24 fixed effect **+0.127 [0.052, 0.202], t=3.33, p=0.00092**. Survives session
> (random slope) *and* animal clustering. Quote this, not the per-session signed-rank.
>
> **Pools.** P1-a scores all three factors on the same trials (the motion-complete sessions:
> 613 trials / 11 sessions) — one panel, one pool. Dropping motion recovers all 15 sessions
> (852 trials) and moves nothing (full R² 0.407→0.389 early, 0.132→0.123 late), which is what
> licenses reading the motion bar as *motion does not matter* rather than *motion was not measured*.
> P1-b/d/e use all 15 sessions; P1-c is motion-limited to 11 by definition.
>
> **Two collapse numbers, both real, do not mix them.** Init-dev's *unique R²* collapses 13×
> (0.381→0.029); its *slope* collapses ~7× (+0.275→+0.042, and the late slope is still ≠0 at
> p=0.002). Variance ownership falls faster than the slope because late RMSE is less variable.
> Quote the R² collapse for "what the error is made of" and the slope collapse for "how strongly
> it acts".
>
> ✅ **RESOLVED 2026-08-13 — the quartile panels are now within-session normalized.** In the old
> pooled-trial form the 1–2 Hz *null control* rose as much as the 2–4 Hz effect (CL 2.00→2.34 vs
> 1.93→2.26), so effect and control looked alike and could not be shown together. Cause: each
> session's overall difficulty leaked into the quartile means, and it leaked by a **different
> amount per band** — session-mean δ predicts session-mean RMSE about equally for both
> (r_s=+0.66 for 2–4 Hz, +0.61 for 1–2 Hz), which *hid* 25% of the real 2–4 Hz rise while
> *manufacturing* 52% of the apparent 1–2 Hz rise. Two errors in opposite directions, compressing
> the two panels toward each other. Fix: subtract each session's own mean (over its OL+CL trials
> together, so the OL−CL gap survives), add the grand mean back so the axis stays in %ΔF/F, and
> take **SEM across sessions** — the unit the signed-rank test uses; trial-SEM was ~3× too small
> because trials within a session are not independent. After the fix the 2–4 Hz CL series rises
> 1.88→2.21 and the 1–2 Hz CL series is **flat** (2.04, 2.09, 2.08, 2.07). The two panels may now
> sit side by side, and doing so is the clearest statement of the dissociation in the figure.
>
> ✅ **SUPERSEDED 2026-10-10 (user): 4D is now SESSION-LEVEL** (per-session quartile means on each session's own edges, mean ± SEM across sessions); the pooled view below is kept as the fallback `f4_row2_quartiles_pooled.pdf`. See RESEARCH 2026-10-10.
>
> ~~2026-10-02~~ (user decision): the current `f4_row2_quartiles.m` draws TRIAL-level SEM on
> pooled-trial quartiles (L147-152), not session-SEM as stated above, and this is KEPT on purpose.**
> The display is a pooled trial-level view, and the inference is session-level (LMM
> `RMSE~cond*state+(1+cond|sess)+(1|mouse)`, with a session signed-rank on per-session quartiles).
> The caption must say both. Same convention for Fig 2G (pooled SD curve, trial-bootstrap CI,
> LMM `|dev|~state+(1|sess)` + k/N sessions).
>
> **Also in the figure (quartile family, retained 2026-08-13 — user; redrawn point-and-line).** `factor_olcl_initdev`
> · `factor_olcl_motion` · `factor_olcl_delta` · `claim2_delta_hi24_late` ·
> `claim2_delta_lo12_late` · `claim3_initdev_early_late`. These show the same tests as quartile
> bars in raw %ΔF/F and are kept for the story they tell together with the slope panels. Caveat
> carried from 2026-07-22: `factor_olcl_delta` is the **full-window** version and has a messy
> OL slope (−1.205) — the late-window `factor_slope_delta24` is the canonical delta result.
>
> **Part-1 supplementary panels** (2026-08-13 — user): `delta_burst_gallery.png`
> (`cl_delta_burst_explore.m`) — 252/852 CL trials (30%) carry ≥1 short 0.4–1.5 s delta burst,
> shown against the 1–4 Hz component. ⚠ Burst *count* does **not** predict RMSE (1.74 vs 1.59,
> ranksum p=0.56; every timing variant n.s.); the panel is the qualitative picture of the activity,
> and the quantitative claim is the continuous 2–4 Hz measure in P1-d. And `cl_mse_exemplars.png`
> (`cl_mse_exemplars.m`) — three exemplar trials per error type (initial deviation / motion /
> pre-trial variability), i.e. what each factor *looks like* on a single trial.
>
> **Archived, not deleted** → `paper/images/figure4/_archive_zscored/`: the `_z` (within-session
> z-scored RMSE) variant of every quartile panel — same panels in the units the 2026-08-13 rule
> forbids — plus `claim2_delta_rel_late.{png,pdf}`, the July **1–4 Hz** delta panel superseded by
> the hi24/lo12 pair. All generating code paths are removed, so none can be rebuilt as-is. Every
> other Part-1 image in `figure4/` is dated 2026-08-13 and reproduces from current code.
>
> **Recommended layout (2026-08-13).** Fig 4 is 17 cm wide, so a row holds three 5.4 cm panels.
> Part 1 = **one row of three**: `f4p1_error_decomp` (the claim) → `factor_slope_motion` (feedback
> decouples: line drops) → `factor_slope_delta24` (feedback fails: line rises). The middle and
> right panels are the same plot with opposite outcomes, which is the strongest visual argument in
> the set — they should share a y-axis so the contrast is immediate (currently −0.5…2 vs −2…2.5).
> `factor_slope_delta12` (specificity null) and `factor_slope_initdev` (already summarized by the
> tall early bar in panel 1) go to supplementary and are cited in text.

<details><summary>Prior state-dependence candidate audit (2026-07-21, superseded by the residual reframe)</summary>

> ⚠ **CANDIDATE LIST AUDITED 2026-07-21 — most of the original candidates are unusable.** The old
> list predates the 2026-07-01 signal-power retraction. Audit result (RESEARCH 2026-07-21):
>
> | Candidate | Status |
> |---|---|
> | `prestim_variance.m` K2 · `spectral_mse_sort.m` | **FILES DELETED** (commit `6080273`). "J4/J5" **never existed** in any commit — that description was fictional. |
> | `motion_analysis.m` `fig_ps_mse` (`prestim_dev_vs_mse.pdf`) | **CIRCULAR — do not use.** x = \|dFk(t=0)−ref\| is the *first sample inside* the y-window (RMSE of dFk over 0–3 s). Positive slope is guaranteed by autocorrelation alone. |
> | `trial_state_mse.m` (the "J6" fig) | **ALGEBRAICALLY CIRCULAR — do not use.** x = var(dFk, 0–3 s), y = RMSE(dFk, 0–3 s), *identical window*: RMSE² = var + (mean−ref)². Also no `paperExport` call. |
> | `motion_analysis.m` `figQp` (`motion_quartile_combined.pdf`) | ✅ **USABLE** — motion energy is the only power-independent regressor in the old set. Caveat: its window is −2→+3 s, so it is not purely *pre*-stim; the `pre_trial_3s` mode is the clean version. |
>
> **New primary source: `controller-analysis/ctrl_state_dependence.m` (Stage 5, 2026-07-21)** — state
> estimated as the stim-blind contra-derived Global, not as a magnitude of the ipsi signal. Its
> `s_lvl→o_act` pair is the one genuinely cross-signal, window-disjoint result and is the intended
> Fig 4 headline. Its `s_var→o_loc` and `s_dst→o_loc` pairs are same-signal and must NOT become
> panels as-is. Currently **single-session + exploratory styling** (no `paperFig`/`paperStyle`,
> exports to `paper/images/predictor_saga/`) — blocked on the Stage 1→2 cross-session sweep.
>
> Across the entire old candidate set, the OL-vs-CL slope comparison that motivates the figure was
> **never computed in code** — only two `polyfit` coefficients printed on the retired K2 axes for
> visual comparison. Stage 5 is the first script to actually test it (trial bootstrap, 5000).
</details>

```
row1 (block1→block2):  4A(state→outcome, OL vs CL)   4B(error-contribution model)
row2 (block3):          4C(decomp + reject ρ)  4D(ρ|motion)  4E(ρ|δ)
```
Fit checks: **pending** — sizes set once panels are re-exported at paperStyle from the cross-session sweep.

---

#### Fig 5  [total=17  gap=0.3]
Sine-wave (feedforward) section — panels exported individually, stitched in Illustrator.
**Primary session: s2 = `2026-07-14/1`** (suffix `AL_0048_2026-07-14_1`; reverted from s3 on 2026-08-12).
Sessions s1 `2026-07-01/6` and s3 `2026-07-21/1` appear **only as points inside 5I/5J/5K**.
**All four modes live in ONE panel** per trace figure (not 4 separate per-mode panels) —
mode is encoded by colour, so 5B/5C/5D each carry all of OL / OL+prev / CL / CL+prev.
**Layout re-derived 2026-08-12 from the assembled `Figure5.pdf` itself** (the previous block
described a two-column plan that was never built). Three rows, not two:
```
row1:  5A(6×4)[ext]      5E(5.2×4)         5F(5.2×4)

row2:  col1[12.5]:  5B(12.5×3.5) / 5C(12.5×3.5) / 5D(12.5×3.5)
       col2[4.2]:   5G(4.2×5.4) / 5H(4.2×5.4)          ← H to be DELETED, slot reused

row3:  5I(5.5×4.5)   5J(5.5×4.5)   5K(5.5×4.5)
```
Panel key: **5A** system diagram · **5B** single trial · **5C** trial average ·
**5D** trial-average input · **5E** RMSE over time · **5F** across-trial variance ·
**5G** per-trial RMSE distribution · **5I/5J/5K** across-session RMSE / variance / phase lag.

⚠ **PANEL LETTERS E AND F ARE SWAPPED IN THE ARTWORK.** In `Figure5.pdf` the panel lettered
**E is the variance trace** and **F is the RMSE trace**; in this registry and in the script
filenames, `5E` = RMSE and `5F` = variance. Fix one or the other **before any letter is cited
in the manuscript** — recommendation: relabel the artwork, since the filenames and every log
entry use the registry's convention.

⚠ **5H (single-session phase bar) stays DROPPED** — it duplicates 5K in every session. Deleting
it frees a **4.2 × 5.4** slot in col2, which is the natural home for the proposed error-power
decomposition panel (same size, same column).

Fit checks (gap=0.3 cm) — **re-solved 2026-08-12 against the exported sizes:**
- row1: 6 + 5.2 + 5.2 + 2×0.3 = **17.0/17** ✓ (exact)
- row2: col1(12.5) + col2(4.2) + 0.3 = **17.0/17** ✓ (exact) — matches the fit comment at the
  head of `sine_ff_plots_combined.m`, which has been right all along; the old "11.4 + 5.3"
  in this block was a plan that was never exported.
- col1 inner height: 3×3.5 + 2×0.3 = **11.1 cm**; col2 inner height: 2×5.4 + 0.3 = **11.1 cm**
  ✓ flush by construction.
- row3: 3×5.5 + 2×0.3 = **17.1/17** ✗ **0.1 over.** Either drop the row-3 gap to **0.25**
  (3×5.5 + 2×0.25 = 17.0 ✓, no re-export) or re-cut 5I/5J/5K to **5.47 × 4.5**. Prefer the gap.
- **Total height: 4 + 0.3 + 11.1 + 0.3 + 4.5 = 20.2 cm** ✓ (~2.8 cm spare on a 23 cm page)
- **Shared x-axis in col1:** 5B/5C/5D are the same 4 s time base stacked — only the bottom
  panel (5D, the input) carries the time axis/scalebar; 5B/5C drop theirs. That is what
  buys the vertical room and makes the stack read as one object.

##### Fig 5 — draft manuscript caption
> ⚠ **Rewritten 2026-08-10 for the s3 + combined composition.** The previous caption was written
> for the retired s2 session (2026-07-14) and described the dropped panels G/H. Numbers below are
> s3 + `sine_ff_across_sessions.m`; anything quoted from s2 must be re-derived, not copied.

**Figure 5. Preview cancels the plant's phase lag while feedback reduces tracking error during 1 Hz sinusoidal reference tracking.**
Panels A–F: mouse AL_0048, right (inhibitory) hemisphere, 1 Hz sinusoidal reference, 4 s trials, one representative session (2026-07-21, dark screen; n = 62 / 45 / 34 / 57 trials per mode). Panels I–K pool three sessions from the same mouse and hemisphere. Four control modes appear throughout — open loop (OL), open loop with preview (OL+prev), closed loop (CL), and closed loop with preview (CL+prev): **OL = red, OL+preview = orange, CL = blue, CL+preview = green**. The laser command is gray. Preview advances the reference by 5 samples = 143 ms at 35 Hz, matched to the measured ~160 ms plant lag. Shading is ±SEM across trials unless noted.

**(A)** Control-system schematic. The preview path feeds the reference forward by 143 ms; the feedback path closes on the online kernel-mean ΔF/F.
**(B)** One representative trial per mode, with the sinusoidal reference overlaid (dashed). Time axis shared with C and D.
**(C)** Trial-averaged response per mode. Time axis shared with B and D. The preview modes are visibly in phase with the reference; the non-preview modes lag it.
**(D)** Trial-averaged laser command per mode, on its own scale. Carries the time axis for B–D.
**(E)** Tracking error (RMSE) against time within the trial; shading is ±SEM, transformed to RMSE units (and therefore asymmetric). Early→late change per mode: OL −0.40, OL+prev +0.09, CL +0.06, CL+prev −0.02.
**(F)** Across-trial variance of the response over time, per mode.
**(I)** Total per-trial RMSE per mode for each of the three sessions (points aligned, bar = mean). **Closed loop is below open loop in all three sessions** (OL vs CL, **p = 1.5 × 10⁻⁴**); preview has no significant effect on error (OL vs OL+prev, p = 0.49). Trials with pre-stimulus variance above median + 2.5 SD were excluded as drowsy (16/478).
**(J)** Total across-trial variance per mode per session; closed loop is below open loop in all three.
**(K)** Phase lag of the response relative to the 1 Hz reference, per mode per session. **Preview drives the lag to approximately zero in every session** (s3: OL 60°, OL+prev −9°, CL 37°, CL+prev −24°; preview lookahead = 62°).

ΔF/F is computed from an uncorrected blue SVD. Trial onsets are taken from `traj_on` epochs. Within the representative session alone the open- versus closed-loop difference does not reach significance (p = 0.36); the feedback claim rests on the three-session comparison in I and J. The Friedman test across sessions is not significant (n = 3, p = 0.060).

---

## Draft manuscript captions — Figs 1–4
Same house style as the Fig 5 caption above (results-first title sentence, shared preamble,
then per-panel text). **Statistics are deliberately left as `[n]` / `[p]` placeholders** where
I do not have a verified number on file — fill from the source script's console output rather
than from memory. Fig 5's caption lives with its layout above.

### Figure 1 — draft caption
**Figure 1. A closed-loop optogenetic system for controlling cortical population activity in real time.**
**(A)** Widefield imaging light path. **(B)** Combined optogenetic, electrophysiology and widefield preparation. **(C)** Example spatial SVD component of the widefield signal (AL_0039, 2025-04-19), showing the cortical parcellation from which the control readout is drawn. **(D)** Software interface linking image acquisition, online ΔF/F estimation and laser command. **(E)** Control-system block diagram: the measured kernel-mean ΔF/F is compared against the reference, and a PI controller sets the 638 nm laser command. **(F)** End-to-end loop latency from frame exposure to laser update.
> Panels A, B, D, E, F are schematics/external images; only C is script-generated. Sizes are still `?` in the layout block — set them before assembly.

### Fig 2 — the LTI / time-constant block (TF-A…TF-D), framing decided 2026-08-10

> **The argument is ROBUSTNESS, not sameness.** The weak claim — "the plant is the same in
> every session" — is a hostage to fortune: the moment τ moves between sessions a referee has
> a hole to push on, and τ will move (different animal, expression, window, day). The strong
> claim, and the one matching how the experiment is actually run, is:
>
> **every session gets its own controller anyway, so between-session plant variation is an
> expected operating condition, not a threat. What must hold is (a) that within a session the
> plant is low-order LTI over its own drive range, and (b) that the plant family is tight
> enough that a design transfers.**
>
> That is why the block has four panels rather than a single τ number:
> - **TF-C is the load-bearing one.** If τ slopes with amplitude *inside* a session, the design
>   genuinely breaks — a controller cannot be robust to its own plant moving with the command
>   it sends. Flat = safe. This is the panel to look at first.
> - **TF-A/TF-B state the between-session spread honestly** and, crucially, say whether it is
>   real: the between/within SD ratio separates true inter-experiment variability from fit noise.
> - **TF-D shows the spread doesn't matter** — models swap across sessions at free gain, so the
>   *dynamics* transfer even where the gain doesn't. Gain is re-tuned per session by construction
>   (that is what `fig:cost_landscape` in Methods documents), so free-gain scoring is the correct
>   question, not a concession.
>
> **Both outcomes are publishable.** Ratio ≈ 1 + high swap R² → "one plant, robust design".
> Ratio ≫ 1 + high swap R² → "the plant varies, per-session tuning handles it, and here is the
> range" — which is a *better* Methods story and directly motivates the auto-tuner. Only a low
> swap R² would be a problem, and then Methods must say per-session identification is required.
> The console verdicts in `imp_tf_robust_fig.m` are worded to pick the right sentence for you.
>
> ⚠ **Layout:** Fig 2 row 1 already overflows (18.1/17). Five new panels do not fit in the
> current three-row plan — either TF-A…TF-D become their own row (4+4+5+4.5 + 3×0.3 = 18.4, still
> over; drop TF-C to 4 → 17.4, or move TF-D to supplementary) or the block goes to supplementary
> with only 2C-i in the main figure. **Decide before assembly.**

### Figure 2 — draft caption
**Figure 2. Focal optogenetic inhibition produces a graded, low-order response whose magnitude depends on ongoing cortical state.**
All panels: mouse AL_0033 unless noted; inhibition energy is the mean ΔF/F over 0–200 ms after laser onset.
**(A)** Single-session ΔF/F responses to increasing laser amplitude (2025-01-29). Shading is ±1 SD across trials, shown for the lowest and highest amplitudes to bracket the spread. **(B)** Inhibition energy against laser amplitude for each session, with linear fits; error bars are ±SEM across trials. **(C)** Measured impulse response against the fitted transfer function (±std). **(D)** Step response of the same preparation. **(E)** Across-trial variance around laser onset, with fitted slopes (±SEM). **(F)** Per-trial prediction error against normalised motion (0–1, per session), pooled across sessions; circles = no motion, triangles = motion. **(G)** Pre-stimulus variance against inhibition depth, per amplitude, after motion exclusion. **(H)** Trials sorted by pre-stimulus variance: frequency×trial heatmap with the accompanying trial-rank and delta-power scatters.
> Panel F's x-axis is **per-session min-max normalised** motion (2026-07-21), not a z-score.
> ⚠ **The title sentence is contested.** "whose magnitude depends on ongoing cortical state" is contradicted
> by the 3-session state result (2026-08-03): **motion is null everywhere** (|pooled ρ| ≤ 0.04) and rel-δ →
> gain is +0.058 (Stouffer p = 0.053). The only surviving power-independent effect is rel-δ → *unpredictability*
> (L1DEV), ρ ≈ +0.06. Panels **2G/2H rest on the retracted pre-stim-variance confound** (2026-07-01).
> **Proposed reframe (NOT adopted — user is resolving separately):** the *actuator* is state-invariant and
> low-order, while the *surrounding network activity* is state-dependent — and that is precisely the
> disturbance Fig 4 shows the controller rejecting. Plant invariant + disturbance state-dependent +
> feedback rejects it makes Figs 2 and 4 the same argument at two levels.
> Also pending: **AL_0048 is now a 4th impulse session** (inhibitory only) and appears in no panel here.

### Figure 3 — draft caption
**Figure 3. Closed-loop feedback reduces both trial-to-trial variability and tracking error relative to open loop.**
Single-session panels (A–E): m4 (AL_0033, 2025-02-26). Cross-session panels (F–K): **15 sessions across four mice** (AL_0033, AL_0039, AL_0048, AL_0051); reference −5 % ΔF/F; error is RMSE over 0–3 s after laser onset unless noted. Open loop and closed loop are shown in **red and blue** throughout; the laser input command is gray (solid, bold).
**(A)** A single representative trial, open loop versus closed loop. **(B)** All trials with the trial average (±std). **(C)** Trial-averaged laser command. **(D)** Across-trial variance over time. **(E)** Per-trial RMSE distribution (half-violins). **(F)** Cross-session variance trace (±SEM). **(G)** Per-session trial averages, faint, with the cross-session mean in bold (±SEM). **(H)** Cross-session error distribution; this panel reports **MAE**, not RMSE. **(I)** Open/closed-loop variance ratio split by window (pre, stim, post); asterisks are Wilcoxon. **(J)** Open/closed-loop RMSE ratio split by window (pre, 0–1 s, 1–3 s, post). **(K)** Per-session median tracking error, open versus closed loop, for all 15 sessions. **Closed loop is lower in 14 of 15 sessions (Wilcoxon signed-rank, p = 1.2 × 10⁻⁴).**
> **Cohort 2026-09-07 (user "add al48 al51 all the way", reverses "keep 13"):** all of F–K on **15** sessions / 4 mice; F–K regenerated at 15 (`variance_mse` + `step_response` + `pooled_new_mice` NOHILITE). ⚠ Two sub-analyses still at the old cohort — spontaneous-mean stationarity (13) + motion regression (n=9) — recompute at 15/11. ⚠ Re-assemble `Figure3_extra.pdf` (Illustrator) with the 15-session panels.
> Two more checks before submission: panel H is genuinely MAE and must stay labelled so (project decision 2026-07-16), and the 3H/3J *filenames* still say "MSE" although the metric is RMSE.
> Old panel **(K)** — the three-session step-response TF fit — is now **Fig 2 panel 2I**; do not describe it here.

### Figure 4 — build pipeline *(2026-09-07 — two-mechanism reframe)*

One driver regenerates the whole figure: **`controller-analysis/build_figure4.m`** (run after
`load_sessions.m`; it runs `load_sessions` itself if `mouse`/`fields` are absent). It executes the
blocks in reading order and exports every panel to `paper/images/figure4/`.

**COHORT — 2026-09-07 (user "add al48 al51 … all the way", reverses the earlier same-day "keep 13").**
The whole figure now uses **all 15 sessions / 4 mice** (new-rig AL_0048/AL_0051 included). Scripts
follow `numel(fields)`, so the cohort = whatever `load_sessions` provides. Motion-/spectrum-complete
panels are the **11 with motion (613 CL trials)**; the burst gallery and rejection anchor use all
**15 (752→852 CL trials)**. Updated numbers: anchor **15/15, 1.39×, p=6.1e-5** (diluted from 1.48× —
the two new sessions barely reject: AL_0048 within-session p=0.6, AL_0051 p=0.2); decomposition
613 tr/11 sess (init-dev 0.38→0.03, rel 2–4 Hz 0.09→0.12). ⚠ **Rig-comparability caveat stands** —
absolute OL-vs-CL RMSE for the new build (different opsins/wavelengths) is weaker; the new mice
dilute the headline but do not reverse it (noted in the manuscript).

**FORMAT — no regression/slope panels (user 2026-09-07).** The figure is built from the
exemplar + decomposition-bar style. All linear-fit/slope panels are **out**: `factor_slope_*`,
`distrej_statedep_scatter/slopes`, and the retracted `distrej_decouple_initdev.pdf`. Decoupling is
carried by the **decomposition bars** (init-dev unique-R² collapses across windows inside
`cl_rmse_factor_windows`), not by an OL-vs-CL slope plot.

| Block | Story | Script(s) | Panel file(s) in `figure4/` |
|---|---|---|---|
| **A — disturbance rejection** | the loop rejects the laser disturbance (CL closer to ref than OL, **13/13 sessions, ~1.48×, p=2.4e-4**) | `ctrl_disturbance_rejection.m` `[DISTREJ]` | `disturbance_rejection_pooled_panel.pdf` (panel), `disturbance_rejection_pooled.png`, `disturbance_rejection_persession.png` — **moved from `figure3/` 2026-09-07** |
| **B — error composition** *(the "emotion" panels — user 2026-09-07; also carries decoupling via the decomposition bars)* | what the residual CL error is made of, shown as physiology: init-dev owns the transient, **rel 2–4 Hz** owns the settled window, motion owns none | `cl_rmse_factor_windows.m` (513 tr/9 sess), `cl_mse_exemplars.m` (513/9), `cl_delta_burst_explore.m` (752/13) | `cl_rmse_factor_windows.png`, `cl_mse_exemplars.png`, `delta_burst_gallery.png` |

**Supplementary analysis, NOT a panel:** `ctrl_distrej_statedep.m` `[DRSTATE]` — init-dev decoupling
(OL steep / CL flat, paired **p=0.013, 11/13**). Regression figures; cited in text/supplement only,
deliberately not run by `build_figure4.m`.

**Two-mechanism thesis (agreed 2026-09-07):** feedback *removes* the response's dependence on state
it can act on (initial deviation + motion decouple) and leaves *one irreducible residual* — ongoing
**2–4 Hz** activity, whose contribution to the settled-window error does **not** decouple (the locked
`factor_slope_delta24` result, OL −0.47 → CL +0.85). Block B carries this at the physiology level.

**Still open (do not resolve silently):**
1. **Replace vs supplement.** Block B's three physiology figures are the emotional lead. Whether they
   *replace* the LOCKED summary panels (`f4p1_error_decomp`, and the `factor_slope_*` set now dropped
   by the format decision) or the decomposition bars get re-cut in the exemplar style is **unresolved**
   — the locked Part-1 panels below are untouched pending that call.
2. **Nick's metric.** Block A uses plain RMSE-to-ref (Fig-3 currency), not the ρ or energy-ratio
   metric the 2026-08-10 note attributes to Nick. Confirm RMSE-to-ref is acceptable as the anchor.

### Figure 4 — draft caption *(three-block state-dependence reframe, 2026-07-29)*

> 🔴 **THIS CAPTION IS A PREDICTION THAT DID NOT HOLD — do not write from it. Annotated 2026-08-10.**
> The analyses it describes have since run and returned **null state slopes**. Four things changed:
>
> 1. **D/E are null, not graded.** `[IMP-STATE-QUARTILE]` on m4: **all four Spearman r_s null**
>    (motion OL −0.02 p=0.82 / CL −0.17 p=0.086; rel-δ OL +0.16 p=0.12 / CL −0.13 p=0.18).
>    `[IMP-XSTATE]` across 7 sessions: **no state slope survives** (motion OL +0.078 p=0.63 /
>    CL +0.086 p=0.88; rel-δ OL −0.028 p=0.94 / CL +0.118 p=0.30), Friedman over quartiles n.s.
>    (p=0.098 motion, p=0.69 δ). **What survives is the OFFSET:** OL−CL rejection gain is positive in
>    *every* quartile (+0.38/+0.37/+0.25/+0.62 motion; +0.51/+0.50/+0.46/+0.28 δ).
> 2. **The defensible claim is the opposite framing: rejection is state-INVARIANT.** A null with a
>    consistent OL−CL offset in every bin is a stronger control-theory statement than a slope
>    difference, and it is the opposite of the retracted var/δ "state-dependence" story.
>    ⇒ **The title sentence must be rewritten.** [user decision needed]
> 3. **The metric is retired.** Nick 2026-07-28 requires the **energy ratio**
>    `‖y_actual‖²/‖y_disturbance‖²` (1 = no work, <1 = controller gain), not ρ = ‖A−ref‖/‖G‖.
>    Every ρ number below is in old units and must be recomputed before it is quoted. [user decision needed]
> 4. **Good news not yet in the caption — C now replicates.** `[IMP-XSESS]`: median settled
>    ρ₁₋₃ **OL 1.306 ± 0.366 vs CL 0.879 ± 0.128**; per-session gain **+0.428, 95% CI [+0.228, +0.671],
>    signrank p = 0.0156, CL lower in 7/7 sessions.** Note CL sits **below 1** (net rejection) while OL
>    sits **above 1**. ⚠ Three gates before quoting: (a) **n = 7 sessions but n = 1 MOUSE** (all AL_0033) —
>    not an animal-level claim; (b) **6 of the 7 carry m4's seeded ROI** ([XROI] 2026-08-05) and need
>    re-running with per-session masks; (c) **predictor capacity spans 2→321 unaffected pixels**, and
>    Global is the *denominator* of ρ, so between-session comparisons are capacity-contaminated —
>    the new **R² ≥ 0.85 gate** (`utils/ctrl_r2_floor.m`) may disqualify some of them.
>
> Block 1 (panel A) is still **single-session with a bootstrap CI touching zero** ([−0.501, +0.001]);
> the cross-session sweep has not run. Panels A–E do not exist as PDFs — they are exploratory PNGs in
> `paper/images/predictor_saga/`.

**Figure 4. Closed-loop feedback decouples the controlled response from a state-dependent disturbance carried by the contralateral hemisphere.**
> Draft on the representative session (m4 = AL_0033, 2025-02-26); cross-session stats to fill from the sweep. Open loop red, closed loop blue. Rejection ρ over the 1–3 s steady-state window (0 = full rejection, 1 = disturbance passes).
>
> **(A)** Trial-average state dependence. The pre-stimulus brain state — quantified as the level of the stim-blind contralateral-derived prediction (Global) — predicts the true trial outcome (magnitude of the actual ipsilateral response over 1→3 s). Open loop shows a steep positive slope; closed loop is flat, showing that feedback decouples the outcome from ongoing state (bootstrap OL−CL slope difference, [Δslope], p = [p]). **(B)** Error-contribution model. Per-trial tracking error (RMSE) regressed on initial deviation, motion energy, and relative 2–4 Hz power; ΔR² for each factor over the base model. **(C)** Residual decomposition and rejection. The controlled ipsilateral response splits into a Global component (activity predicted from the contralateral hemisphere with no controller input — the disturbance) and a Local component (actual − Global, the controller effect); per-trial disturbance rejection ρ = ‖A−ref‖/‖G‖ over 1–3 s is lower in closed loop (median ρ [OL] vs [CL], rank-sum p = [p]). **(D)** ρ binned by pre-trial motion-energy quartile (low→high) and **(E)** by relative 2–4 Hz (delta) power quartile, open and closed loop; Spearman r_s per condition. State definitions are identical across all three blocks (motion −2 s→trial end; relative δ −2 s→stim end).
> Panel sources: A `ctrl_state_dependence.m` (`s_lvl→o_act`); B `cl_mse_factors.m` / `cl_rmse_factor_windows.m`; C `[IMP-PROOF-FIG]`/`[IMP-REJECT]`; D,E `[IMP-STATE-QUARTILE]` (`internal_model_principle.m`). Supplementary: contra→ipsi predictor CV-R² validity + distributed contralateral co-suppression (`stim_network_coupling.m`) supports treating Global as a shared-network disturbance.