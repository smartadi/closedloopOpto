"""Session-level tests of the high/low state spectra (Fig 4E), plus the per-frequency curves for the
paper panels (Fig 4E, supplementary state figure). Hub #92, 2026-11-13.

Math approved by Aditya 2026-11-13 ("Do state spectra tests", after the method block posted in chat
that evening). For session s, condition c (OL, CL), state k and band b:

    P_Q(f)   mean periodogram of the 0-3 s residual (trial minus condition mean, x n/(n-1)) over the
             trials of state quartile Q (cut points on OL+CL pooled; >= 3 trials per quartile, else
             the session drops out of that cell). Same spectra and quartiles as state_spectra.py.
    y_scb  = ln( mean_{f in b} P_Q4(f) / mean_{f in b} P_Q1(f) ),  b in {0.5-1, 1-3, 3-6 Hz}
    test 1   mean_s y_scb = 0, one-sample t across sessions (tests.sess_test, log scale), per c.
    test 2   d_sb = y_sCLb - y_sOLb, mean_s d_sb = 0, paired across sessions.
    family   2 states (motion, absolute 1-4 Hz) x 3 bands x 3 tests = 18, Holm within each state
             window; run with the state over the locked [-2,+3) s window and over [-5,0) s laser off.
             For absolute 1-4 Hz power the locked window is circular (the state and the 0-3 s spectrum
             share 1-4 Hz power); the laser-off result is the check.
Relative 1-4 Hz power (1-4 Hz / 0.4-10 Hz, approved 2026-11-13 "Yes keep this") gets curves only,
for the supplement; it is not in the test family.

CL/OL within a quartile (Fig 4E from 2026-12-04, hub #117). Math approved by Aditya 2026-12-04:
"Approve" (method block posted in chat that day; RESEARCH L-2026-12-04-g and -h). Same P_Q(f) as above:

    R_sQ(f)  = P_CL,sQ(f) / P_OL,sQ(f),  Q in {Q1, Q4}, over the sessions whose four cells (OL Q1, OL Q4,
               CL Q1, CL Q4) all have >= 3 trials (the same sessions for Q1 and Q4)
    G_Q(f)   = exp( mean_s ln R_sQ(f) ),  band = 2.5th and 97.5th percentiles of G_Q over 5000 session
               resamples (own generator, so the outputs above stay byte-identical)
    No new test. Test 2 above is ln(R_Q4 / R_Q1) of the band-mean ratios (asserted in main()).
    Both state windows: the locked window for the paper panel, laser off as the check (in the locked
    window the loop moves CL trials into the absolute 1-4 Hz Q4, L-2026-12-04-g).

Run from the project root:
    stats_v2/.venv/Scripts/python.exe -I stats_v2/state_spectra_tests.py
OUT  data/stats_v2/corrected/state_spectra_tests.csv   (one row per state x window x band x test)
     data/stats_v2/corrected/state_spectra_curves.csv  (per-frequency group ratio and 95% band)
     data/stats_v2/corrected/state_spectra_q14_curves.csv  (group Q1 and Q4 spectra, 2026-12-04)
     data/stats_v2/corrected/state_spectra_clol_q_curves.csv  (CL/OL within Q1 and Q4, 2026-12-04)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.stdout.reconfigure(encoding="utf-8")

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

import loader  # noqa: E402
import metrics as M  # noqa: E402
import tests as T  # noqa: E402
from sensitivity import FREQ  # noqa: E402
from state_spectra import OUT, PERI, PRE5, condition_spectra, state_value  # noqa: E402

BANDS = {"0.5-1 Hz": (0.5, 1.0), "1-3 Hz": (1.0, 3.0), "3-6 Hz": (3.0, 6.0)}
WINDOWS = {"locked [-2,+3) s": PERI, "laser off [-5,0) s": PRE5}
TESTED = ("motion", "abs14")
CURVES = ("motion", "abs14", "rel14")
N_BOOT = 5000
RNG = np.random.default_rng(20261110)
RNG_CLOL = np.random.default_rng(20261204)   # CL/OL within quartile only; RNG's draws are unchanged


def state_val(s, st, o, rng):
    if st == "rel14":
        seg = M.segment(s["dFk"], o, rng)
        if not np.all(np.isfinite(seg)):
            return np.nan
        return M.bandpower(seg, 1, 4) / M.bandpower(seg, 0.4, 10)
    return state_value(s, st, o, rng)


def quartile_spectra(s, sp, st, rng):
    """{c: (P_Q1(f), P_Q4(f), n_Q1, n_Q4)} for one session, or None for a cell with < 3 trials."""
    v = np.array([state_val(s, st, o, rng) for o in s["onset"]])
    use = np.zeros(len(v), bool)
    for c in ("OL", "CL"):
        use[sp[c]["idx"]] = True
    use &= np.isfinite(v)
    edges = np.quantile(v[use], [0.25, 0.5, 0.75])
    out = {}
    for c in ("OL", "CL"):
        vi = v[sp[c]["idx"]]
        q = np.where(np.isfinite(vi), np.searchsorted(edges, vi, side="right"), -1)
        n1, n4 = int(np.sum(q == 0)), int(np.sum(q == 3))
        P = sp[c]["resid"]
        out[c] = None if min(n1, n4) < 3 else (P[q == 0].mean(axis=0), P[q == 3].mean(axis=0), n1, n4)
    return out


def band_log_ratio(P1, P4, f0, f1):
    k = (FREQ >= f0) & (FREQ < f1)
    return float(np.log(P4[k].mean() / P1[k].mean()))


def clol_quartile(per):
    """CL/OL within Q1 and Q4 (docstring, 2026-12-04). per: [(mouse, quartile_spectra(...))].
    Returns (lnR1, lnR4) as sessions x frequencies, over the sessions with all four cells."""
    both = [q for _, q in per if q["OL"] is not None and q["CL"] is not None]
    lnR1 = np.array([np.log(q["CL"][0]) - np.log(q["OL"][0]) for q in both])
    lnR4 = np.array([np.log(q["CL"][1]) - np.log(q["OL"][1]) for q in both])
    return lnR1, lnR4, both


def main():
    # check: identical quartile spectra give y = 0
    P = np.linspace(1, 2, len(FREQ))
    assert abs(band_log_ratio(P, P, 0.5, 1.0)) < 1e-12
    # check: identical OL and CL spectra give R = 1 in both quartiles
    same = {"OL": (P, 2 * P, 5, 5), "CL": (P, 2 * P, 5, 5)}
    r1, r4, _ = clol_quartile([("m", same)])
    assert np.all(np.abs(r1) < 1e-12) and np.all(np.abs(r4) < 1e-12)

    oc = pd.read_csv(OUT.parent / "onsets_corrected.csv")
    onsets = {k: g["onset_frame"].to_numpy() - 1 for k, g in oc.groupby("session")}
    sess = [loader.load_session(sid, onset_frames=onsets.get(sid)) for sid in loader.SESSION_IDS]
    spectra = [condition_spectra(s) for s in sess]

    test_rows, curve_rows, q14_rows, clol_rows = [], [], [], []
    for wname, rng in WINDOWS.items():
        fam = []
        for st in CURVES:
            per = []   # (mouse, {c: quartile spectra or None})
            for s, sp in zip(sess, spectra):
                if st == "motion" and not s["has_motion"]:
                    continue
                per.append((s["mouse"], quartile_spectra(s, sp, st, rng)))
            # per-frequency curves (group = geometric mean over sessions, session bootstrap band)
            for c in ("OL", "CL"):
                A = np.array([np.log(q[c][1]) - np.log(q[c][0]) for _, q in per if q[c] is not None])
                n = len(A)
                boot = np.array([A[RNG.integers(0, n, n)].mean(axis=0) for _ in range(N_BOOT)])
                lo, hi = np.percentile(boot, [2.5, 97.5], axis=0)
                m = A.mean(axis=0)
                for f, a, b, d in zip(FREQ, m, lo, hi):
                    curve_rows.append({"window": wname, "state": st, "cond": c, "freq": f,
                                       "ratio": np.exp(a), "lo": np.exp(b), "hi": np.exp(d), "n_sessions": n})
                # Q1 and Q4 spectra themselves, the denominator and numerator of the ratio above, same
                # sessions, group = geometric mean over sessions (2026-12-04, Aditya: OL Q1/Q4 spectra
                # beneath 4A; RESEARCH L-2026-12-04-c). Output only: no random draws, the ratio is unchanged.
                G1 = np.exp(np.mean([np.log(q[c][0]) for _, q in per if q[c] is not None], axis=0))
                G4 = np.exp(np.mean([np.log(q[c][1]) for _, q in per if q[c] is not None], axis=0))
                for f, p1, p4 in zip(FREQ, G1, G4):
                    q14_rows.append({"window": wname, "state": st, "cond": c, "freq": f,
                                     "P_Q1": p1, "P_Q4": p4, "n_sessions": n})
                nmin = min(min(q[c][2], q[c][3]) for _, q in per if q[c] is not None)
                print(f"{wname:20s} {st:7s} {c}: {n} sessions, fewest trials in Q1 or Q4 = {nmin}")
            # CL/OL within Q1 and within Q4 (4E from 2026-12-04; math in the docstring)
            lnR1, lnR4, both = clol_quartile(per)
            nb = len(both)
            # check: swapping OL and CL gives 1/R
            sw = [(mo, {"OL": q["CL"], "CL": q["OL"]}) for mo, q in per]
            s1, s4, _ = clol_quartile(sw)
            assert np.allclose(s1, -lnR1) and np.allclose(s4, -lnR4)
            # check: ln(R_Q4 / R_Q1) of band means equals test 2 (y_CL - y_OL), session by session
            for f0, f1 in BANDS.values():
                k = (FREQ >= f0) & (FREQ < f1)
                d_reg = np.array([np.log(q["CL"][1][k].mean() / q["OL"][1][k].mean())
                                  - np.log(q["CL"][0][k].mean() / q["OL"][0][k].mean()) for q in both])
                d_t2 = np.array([band_log_ratio(q["CL"][0], q["CL"][1], f0, f1)
                                 - band_log_ratio(q["OL"][0], q["OL"][1], f0, f1) for q in both])
                assert np.max(np.abs(d_reg - d_t2)) < 1e-12, (wname, st, f0)
            idx = RNG_CLOL.integers(0, nb, (N_BOOT, nb))
            for qname, L in (("Q1", lnR1), ("Q4", lnR4)):
                boot = np.array([L[i].mean(axis=0) for i in idx])
                lo, hi = np.percentile(boot, [2.5, 97.5], axis=0)
                for f, a, b, d in zip(FREQ, L.mean(axis=0), lo, hi):
                    clol_rows.append({"window": wname, "state": st, "quartile": qname, "freq": f,
                                      "ratio": np.exp(a), "lo": np.exp(b), "hi": np.exp(d), "n_sessions": nb})
            print(f"{wname:20s} {st:7s} CL/OL within Q1 and Q4: {nb} sessions")
            if st not in TESTED:
                continue
            for bname, (f0, f1) in BANDS.items():
                y = {c: np.array([band_log_ratio(q[c][0], q[c][1], f0, f1) if q[c] is not None else np.nan
                                  for _, q in per]) for c in ("OL", "CL")}
                mice = np.array([mo for mo, _ in per])
                for test, vals in (("Q4/Q1 OL", y["OL"]), ("Q4/Q1 CL", y["CL"]),
                                   ("CL vs OL", y["CL"] - y["OL"])):
                    r = T.sess_test(np.exp(vals), mice, log=True)
                    fam.append({"window": wname, "state": st, "band": bname, "test": test,
                                "ratio": r["effect"], "ci_lo": r["ci_lo"], "ci_hi": r["ci_hi"],
                                "p": r["p"], "k": r["k"], "n": r["n"], "mouse_k": r.get("mouse_k"),
                                "lomo_worst_p": r.get("lomo_worst_p")})
        ph = T.holm([row["p"] for row in fam])
        for row, h in zip(fam, ph):
            row["p_holm"] = float(h)
        test_rows += fam

    tdf = pd.DataFrame(test_rows)
    tdf.to_csv(OUT / "state_spectra_tests.csv", index=False)
    pd.DataFrame(curve_rows).to_csv(OUT / "state_spectra_curves.csv", index=False)
    pd.DataFrame(q14_rows).to_csv(OUT / "state_spectra_q14_curves.csv", index=False)
    pd.DataFrame(clol_rows).to_csv(OUT / "state_spectra_clol_q_curves.csv", index=False)
    with pd.option_context("display.width", 200, "display.max_rows", 100):
        show = tdf[["window", "state", "band", "test", "ratio", "ci_lo", "ci_hi", "p", "p_holm", "k", "n"]]
        print(show.to_string(index=False, float_format=lambda x: f"{x:.3g}"))
    print(f"wrote {OUT / 'state_spectra_tests.csv'} and state_spectra_curves.csv")


if __name__ == "__main__":
    main()
