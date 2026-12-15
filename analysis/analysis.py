"""
analysis.py  --  runs once on the FULL synthetic file (all 80,000 rows) and stores:
    summary.json                  the only file the web pages read
    analysis/outputs/*.csv        every table behind every number
    figures/*.png                 charts for the report and the pages

Tuath Remit is FICTITIOUS and the data is SYNTHETIC.
Run:  python analysis/analysis.py   (after python generate.py)
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "analysis" / "outputs"
FIG = ROOT / "figures"
OUT.mkdir(parents=True, exist_ok=True)
FIG.mkdir(exist_ok=True)

THRESHOLD = 0.75          # translation confidence below which a native speaker should read the report
NATIVE_MIN_PER_REPORT = 30  # assumption: native-speaker minutes per report (read, call back, freeze)
SF_TYPES = ["scam_report", "unauthorised_payment"]
GROUP_ORDER = ["English", "Other language, machine translated", "Other language, native speaker"]
SHIFT_ORDER = ["day", "evening", "night"]
LANG_NAME = {"en": "English", "pt": "Portuguese", "hi": "Hindi", "tl": "Tagalog", "yo": "Yoruba"}
COL = {"English": "#257de0", "Other language, machine translated": "#f47230",
       "Other language, native speaker": "#00b894"}
SHORT = {"English": "English", "Other language, machine translated": "Machine translated",
         "Other language, native speaker": "Native speaker"}

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.edgecolor": "#999999",
                     "axes.titleweight": "bold", "axes.titlesize": 13, "axes.titlelocation": "left",
                     "figure.dpi": 150, "savefig.bbox": "tight"})

summary = {"firm": "Tuath Remit (FICTITIOUS)", "data": "SYNTHETIC: data/support_contacts.csv made by generate.py, seed 20261208",
           "period": "1 Dec 2025 to 30 Nov 2026", "clock": "minutes from report arriving (created_at) to funds freeze logged",
           "shifts": "day 08:00-15:59, evening 16:00-23:59, night 00:00-07:59 (Irish time)",
           "threshold": THRESHOLD}

# ------------------------------------------------------------------ preparation
df = pd.read_csv(ROOT / "data" / "support_contacts.csv")
prep = [{"step": "Load full main table", "filter": "none", "rows": len(df)}]
sf = df[df.final_case_type.isin(SF_TYPES)].copy()
prep.append({"step": "Keep scam and fraud reports", "filter": "final_case_type in (scam_report, unauthorised_payment)",
             "rows": len(sf)})
sf["group"] = np.where(sf.language == "en", GROUP_ORDER[0],
                       np.where(sf.translation_route == "machine_translation", GROUP_ORDER[1], GROUP_ORDER[2]))
still_possible = sf[sf.funds_status != "paid_out_before_report"].copy()
prep.append({"step": "For money saved only: drop reports where money had already left when reported",
             "filter": "funds_status != paid_out_before_report", "rows": len(still_possible)})
still_possible["saved"] = still_possible.funds_status == "frozen_in_time"
prep_df = pd.DataFrame(prep)
prep_df.to_csv(OUT / "preparation_counts.csv", index=False)
grp_shift_counts = sf.pivot_table(index="group", columns="shift", values="contact_id", aggfunc="count") \
    .reindex(GROUP_ORDER)[SHIFT_ORDER]
grp_shift_counts.to_csv(OUT / "counts_group_by_shift.csv")
summary["preparation"] = prep
summary["counts_group_by_shift"] = {g: {s: int(grp_shift_counts.loc[g, s]) for s in SHIFT_ORDER} for g in GROUP_ORDER}
summary["counts_language"] = {LANG_NAME[k]: int(v) for k, v in sf.language.value_counts().items()}

# ------------------------------------------------------------------ F1 hidden figure (3-way split x shift)
hf = sf.groupby(["group", "shift"]).minutes_to_freeze.agg(["count", "median"]).reset_index()
hf_all = sf.groupby("group").minutes_to_freeze.agg(["count", "median", "mean"]).reindex(GROUP_ORDER)
hf.to_csv(OUT / "F1_hidden_figure.csv", index=False)
hf_all.to_csv(OUT / "F1_hidden_figure_all_shifts.csv")
summary["hidden_figure"] = {
    "title": "Median minutes from scam report to funds frozen",
    "file": "data/support_contacts.csv",
    "filter": "final_case_type in (scam_report, unauthorised_payment); group by language/translation_route and shift",
    "rows": int(len(sf)),
    "by_group": {g: {"median": round(float(hf_all.loc[g, "median"]), 1), "mean": round(float(hf_all.loc[g, "mean"]), 1),
                     "n": int(hf_all.loc[g, "count"])} for g in GROUP_ORDER},
    "by_group_shift": {g: {s: {"median": round(float(hf[(hf.group == g) & (hf["shift"] == s)]["median"].iloc[0]), 1),
                               "n": int(hf[(hf.group == g) & (hf["shift"] == s)]["count"].iloc[0])}
                           for s in SHIFT_ORDER} for g in GROUP_ORDER},
    "overall_median": round(float(sf.minutes_to_freeze.median()), 1),
}

fig, ax = plt.subplots(figsize=(8, 4.4))
w = 0.26
x = np.arange(3)
for i, g in enumerate(GROUP_ORDER):
    vals = [summary["hidden_figure"]["by_group_shift"][g][s]["median"] for s in SHIFT_ORDER]
    bars = ax.bar(x + (i - 1) * w, vals, w - 0.02, color=COL[g], label=SHORT[g])
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + 2, f"{v:.0f}", ha="center", va="bottom", fontsize=9, color="#333")
ax.set_xticks(x, ["Day\n08:00-16:00", "Evening\n16:00-24:00", "Night\n00:00-08:00"])
ax.set_ylabel("Median minutes to freeze")
ax.set_title("How long until the money is frozen?")
ax.legend(frameon=False, loc="upper left")
ax.yaxis.grid(True, color="#e5e5e5"); ax.set_axisbelow(True)
fig.text(0.0, -0.04, f"Synthetic data, fictitious firm. File: data/support_contacts.csv. Filter: scam and fraud reports "
         f"(n = {len(sf):,}). Clock: report arrives to freeze logged.", fontsize=8, color="#666")
fig.savefig(FIG / "fig1_hidden_figure.png"); plt.close(fig)

# ------------------------------------------------------------------ F2 mechanism: where the extra minutes come from
mt = sf[sf.translation_route == "machine_translation"].copy()
eng_mean = sf[sf.group == GROUP_ORDER[0]].minutes_to_freeze.mean()
mt["kind"] = np.where(mt.misread_case_type == 1, "misread case type",
                      np.where(mt.agent_override == 1, "agent override", "read correctly"))
mech = mt.groupby("kind").minutes_to_freeze.agg(["count", "median", "mean"])
extra = (mt.minutes_to_freeze - eng_mean)
share = (extra.groupby(mt.kind).sum() / extra.sum())
mech["share_of_extra_minutes"] = share
mech.to_csv(OUT / "F2_mechanism.csv")
summary["mechanism"] = {
    "file": "data/support_contacts.csv",
    "filter": "scam and fraud reports, translation_route = machine_translation; extra minutes measured against the English mean",
    "misread_rate": round(float(mt.misread_case_type.mean()), 3),
    "n_mt": int(len(mt)),
    "kinds": {k: {"n": int(mech.loc[k, "count"]), "median": round(float(mech.loc[k, "median"]), 1),
                  "share_of_extra": round(float(mech.loc[k, "share_of_extra_minutes"]), 3)} for k in mech.index},
    "english_mean": round(float(eng_mean), 1),
}

# ------------------------------------------------------------------ F3 threshold: misread rate by confidence band
mtr = mt[mt.agent_override == 0].copy()
bins = [0, 0.55, 0.60, 0.65, 0.70, 0.75, 0.80, 0.85, 1.0]
mtr["band"] = pd.cut(mtr.mt_confidence, bins, right=False)
thr = mtr.groupby("band", observed=True).misread_case_type.agg(["count", "mean"]).reset_index()
thr["band"] = thr["band"].astype(str)
thr.to_csv(OUT / "F3_threshold.csv", index=False)
below = mtr[mtr.mt_confidence < THRESHOLD]; above = mtr[mtr.mt_confidence >= THRESHOLD]
summary["threshold_finding"] = {
    "file": "data/support_contacts.csv",
    "filter": "scam and fraud, machine_translation, agent_override = 0; mt_confidence bands",
    "bands": [{"band": r.band, "n": int(r["count"]), "misread_rate": round(float(r["mean"]), 3)} for _, r in thr.iterrows()],
    "misread_below": round(float(below.misread_case_type.mean()), 3), "n_below": int(len(below)),
    "misread_above": round(float(above.misread_case_type.mean()), 3), "n_above": int(len(above)),
}
fig, ax = plt.subplots(figsize=(8, 4.2))
labels = ["under\n0.55", "0.55-\n0.60", "0.60-\n0.65", "0.65-\n0.70", "0.70-\n0.75", "0.75-\n0.80", "0.80-\n0.85", "0.85\nand up"]
vals = thr["mean"].values * 100
colors = ["#f47230" if b < THRESHOLD else "#b9b9b9" for b in bins[:-1]]
bars = ax.bar(labels, vals, color=colors, width=0.7)
for b, v, n in zip(bars, vals, thr["count"].values):
    ax.text(b.get_x() + b.get_width() / 2, v + 1.5, f"{v:.0f}%", ha="center", fontsize=9)
    ax.text(b.get_x() + b.get_width() / 2, -7, f"n={n}", ha="center", fontsize=7.5, color="#666")
ax.axvline(4.5, color="#191919", ls="--", lw=1.2)
ax.text(4.55, max(vals) * 0.92, "Proposed line: 0.75\nbelow it, a native\nspeaker reads it", fontsize=9)
ax.set_ylim(-10, max(vals) + 12)
ax.set_ylabel("% of reports put in the wrong case type")
ax.set_xlabel("Translation engine confidence score")
ax.set_title("When the engine is unsure, scam reports get misread")
fig.text(0.0, -0.10, "Synthetic data, fictitious firm. Filter: scam and fraud reports, machine translated, no agent override "
         f"(n = {len(mtr):,}).", fontsize=8, color="#666")
fig.savefig(FIG / "fig2_threshold.png"); plt.close(fig)

# ------------------------------------------------------------------ F4 override penalty (emergent)
ov = mt[mt.misread_case_type == 0].copy()
ovt = ov.groupby(["shift", "agent_override"]).minutes_to_freeze.agg(["count", "median"]).reset_index()
ovt.to_csv(OUT / "F4_override_penalty.csv", index=False)
ov_rate = mt.groupby("shift").agent_override.mean()
mt["qband"] = pd.cut(mt.queue_at_arrival, [-1, 8, 12, 16, 999], labels=["0-8", "9-12", "13-16", "17+"])
ov_q = mt.groupby("qband", observed=True).agent_override.agg(["count", "mean"])
ov_q.to_csv(OUT / "F4_override_rate_by_queue.csv")
summary["override_finding"] = {
    "file": "data/support_contacts.csv",
    "filter": "scam and fraud, machine_translation, misread_case_type = 0; split by agent_override and shift",
    "median": {s: {"kept_machine": round(float(ovt[(ovt["shift"] == s) & (ovt.agent_override == 0)]["median"].iloc[0]), 1),
                   "asked_native": round(float(ovt[(ovt["shift"] == s) & (ovt.agent_override == 1)]["median"].iloc[0]), 1),
                   "n_asked": int(ovt[(ovt["shift"] == s) & (ovt.agent_override == 1)]["count"].iloc[0])}
               for s in SHIFT_ORDER},
    "override_rate_by_shift": {s: round(float(ov_rate[s]), 3) for s in SHIFT_ORDER},
    "override_rate_by_queue": {str(k): round(float(v), 3) for k, v in ov_q["mean"].items()},
}
fig, axes = plt.subplots(1, 2, figsize=(10, 4.2))
ax = axes[0]
for i, (k, c, lab) in enumerate([(0, "#f47230", "Trusted the machine"), (1, "#6a4ce2", "Asked a native speaker")]):
    vals = [summary["override_finding"]["median"][s]["kept_machine" if k == 0 else "asked_native"] for s in SHIFT_ORDER]
    bars = ax.bar(np.arange(3) + (i - 0.5) * 0.36, vals, 0.34, color=c, label=lab)
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + 2, f"{v:.0f}", ha="center", fontsize=9)
ax.set_xticks(np.arange(3), ["Day", "Evening", "Night"])
ax.set_ylabel("Median minutes to freeze")
ax.set_title("Agents who doubt the machine look slower")
ax.legend(frameon=False, loc="upper left", fontsize=9)
ax = axes[1]
qv = ov_q["mean"].values * 100
bars = ax.bar(list(ov_q.index.astype(str)), qv, color="#6a4ce2", width=0.6)
for b, v in zip(bars, qv):
    ax.text(b.get_x() + b.get_width() / 2, v + 0.5, f"{v:.0f}%", ha="center", fontsize=9)
ax.set_xlabel("Contacts waiting in the queue when the report arrived")
ax.set_ylabel("% of reports passed to a native speaker")
ax.set_title("...and doubt less when busy")
fig.text(0.0, -0.05, "Synthetic data, fictitious firm. Filter: scam and fraud reports, machine translated "
         "(left: misread cases removed).", fontsize=8, color="#666")
fig.tight_layout(); fig.savefig(FIG / "fig3_override.png"); plt.close(fig)

# ------------------------------------------------------------------ F5 money saved: the total that misleads (emergent)
tot = still_possible.groupby("group").saved.agg(["count", "mean"]).reindex(GROUP_ORDER)
byc = still_possible.pivot_table(index="corridor", columns="group", values="saved", aggfunc="mean").reindex(columns=GROUP_ORDER)
byc_n = still_possible.pivot_table(index="corridor", columns="group", values="saved", aggfunc="count").reindex(columns=GROUP_ORDER)
mix = still_possible.pivot_table(index="group", columns="corridor", values="contact_id", aggfunc="count").reindex(GROUP_ORDER)
mix = mix.div(mix.sum(axis=1), axis=0)
tot.to_csv(OUT / "F5_saved_total.csv"); byc.to_csv(OUT / "F5_saved_by_corridor.csv"); byc_n.to_csv(OUT / "F5_saved_by_corridor_n.csv")
mix.to_csv(OUT / "F5_corridor_mix.csv")
# gap inside corridors, weighted by the non-English corridor mix
w_ne = still_possible[still_possible.group != GROUP_ORDER[0]].corridor.value_counts(normalize=True)
within_gap = sum(w_ne[c] * (byc.loc[c, GROUP_ORDER[0]] - byc.loc[c, GROUP_ORDER[1]]) for c in w_ne.index)
summary["money_finding"] = {
    "file": "data/support_contacts.csv",
    "filter": "scam and fraud, funds_status != paid_out_before_report; saved = funds_status == frozen_in_time",
    "rows": int(len(still_possible)),
    "total_saved_rate": {g: round(float(tot.loc[g, "mean"]), 3) for g in GROUP_ORDER},
    "by_corridor": {c: {g: {"rate": round(float(byc.loc[c, g]), 3), "n": int(byc_n.loc[c, g])} for g in GROUP_ORDER}
                    for c in ["BR", "PH", "IN", "NG"]},
    "corridor_mix": {g: {c: round(float(mix.loc[g, c]), 3) for c in mix.columns} for g in GROUP_ORDER},
    "raw_gap_english_vs_mt": round(float(tot.loc[GROUP_ORDER[0], "mean"] - tot.loc[GROUP_ORDER[1], "mean"]), 3),
    "within_corridor_gap_english_vs_mt": round(float(within_gap), 3),
}
fig, axes = plt.subplots(1, 2, figsize=(10.5, 4.3), gridspec_kw={"width_ratios": [1, 2.2]})
ax = axes[0]
vals = tot["mean"].values * 100
bars = ax.bar([SHORT[g].replace(" ", "\n") for g in GROUP_ORDER], vals, color=[COL[g] for g in GROUP_ORDER], width=0.6)
for b, v in zip(bars, vals):
    ax.text(b.get_x() + b.get_width() / 2, v + 1, f"{v:.0f}%", ha="center", fontsize=9)
ax.set_ylim(0, 100); ax.set_ylabel("% of reports frozen before payout")
ax.set_title("All corridors together")
ax = axes[1]
cors = ["BR", "PH", "IN", "NG"]; cname = {"BR": "Brazil\n(payout ~40 min)", "PH": "Philippines\n(~60 min)",
                                          "IN": "India\n(~150 min)", "NG": "Nigeria\n(~300 min)"}
for i, g in enumerate(GROUP_ORDER):
    vals = [byc.loc[c, g] * 100 for c in cors]
    ns = [byc_n.loc[c, g] for c in cors]
    bars = ax.bar(np.arange(4) + (i - 1) * 0.26, vals, 0.24, color=COL[g], label=SHORT[g])
    for b, v, n in zip(bars, vals, ns):
        ax.text(b.get_x() + b.get_width() / 2, v + 1, f"{v:.0f}", ha="center", fontsize=8)
ax.set_xticks(np.arange(4), [cname[c] for c in cors], fontsize=9)
ax.set_ylim(0, 110); ax.legend(frameon=False, fontsize=8, ncol=3, loc="upper left")
ax.set_title("Same thing, one corridor at a time")
fig.text(0.0, -0.06, "Synthetic data, fictitious firm. Filter: scam and fraud reports where the money had not already left "
         f"(n = {len(still_possible):,}). Nigeria native speaker n = {int(byc_n.loc['NG', GROUP_ORDER[2]])}, treat with care.",
         fontsize=8, color="#666")
fig.tight_layout(); fig.savefig(FIG / "fig4_money_by_corridor.png"); plt.close(fig)

# ------------------------------------------------------------------ F6 rare event: Yoruba at night (emergent, only scale shows it)
ln = sf[sf.language != "en"].pivot_table(index="language", columns="shift", values="minutes_to_freeze",
                                          aggfunc=["count", "median"])
ln.to_csv(OUT / "F6_language_by_shift.csv")
yo_night = sf[(sf.language == "yo") & (sf["shift"] == "night")]
shifts = pd.read_csv(ROOT / "data" / "shifts.csv")
no_speaker = {}
for lg in ["pt", "hi", "tl", "yo"]:
    no_speaker[LANG_NAME[lg]] = {s: round(float((shifts[shifts["shift"] == s][f"speakers_{lg}"] == 0).mean()), 3)
                                 for s in SHIFT_ORDER}
pd.DataFrame(no_speaker).to_csv(OUT / "F6_share_of_shifts_with_no_speaker.csv")
summary["rare_event"] = {
    "file": "data/support_contacts.csv + data/shifts.csv",
    "filter": "scam and fraud, language = yo, shift = night",
    "n": int(len(yo_night)), "share_of_all_rows": round(len(yo_night) / len(df), 5),
    "median": round(float(yo_night.minutes_to_freeze.median()), 1),
    "median_yo_day": round(float(sf[(sf.language == "yo") & (sf["shift"] == "day")].minutes_to_freeze.median()), 1),
    "by_language_shift": {LANG_NAME[lg]: {s: {"median": round(float(ln[("median", s)][lg]), 1), "n": int(ln[("count", s)][lg])}
                                          for s in SHIFT_ORDER} for lg in ["pt", "hi", "tl", "yo"]},
    "share_of_shifts_with_no_speaker": no_speaker,
}

# ------------------------------------------------------------------ F7 pattern over time (planted chain P1 + P4)
sf["month"] = sf.created_at.str[:7]
mon = sf.pivot_table(index="month", columns="group", values="minutes_to_freeze", aggfunc="median")[GROUP_ORDER]
mon.to_csv(OUT / "F7_monthly.csv")
mvol = df.assign(month=df.created_at.str[:7]).groupby("month").size()
summary["trend"] = {"file": "data/support_contacts.csv", "filter": "scam and fraud; median by month and group",
                    "monthly_median": {m: {SHORT[g]: round(float(mon.loc[m, g]), 1) for g in GROUP_ORDER} for m in mon.index},
                    "contacts_first_month": int(mvol.iloc[0]), "contacts_last_month": int(mvol.iloc[-1])}
fig, ax = plt.subplots(figsize=(8, 4))
for g in GROUP_ORDER:
    ax.plot(range(len(mon)), mon[g].values, color=COL[g], lw=2, marker="o", ms=4, label=SHORT[g])
ax.set_xticks(range(len(mon)), [pd.Timestamp(m + "-01").strftime("%b\n%y") for m in mon.index], fontsize=8)
ax.set_ylabel("Median minutes to freeze"); ax.legend(frameon=False, ncol=3, loc="upper left", fontsize=9); ax.set_ylim(35, 70)
ax.set_title("Getting slower as the firm grows")
ax.yaxis.grid(True, color="#e5e5e5"); ax.set_axisbelow(True)
fig.text(0.0, -0.05, f"Synthetic data, fictitious firm. Contacts per month: {mvol.iloc[0]:,} (Dec 25) to {mvol.iloc[-1]:,} "
         "(Nov 26); agents did not grow.", fontsize=8, color="#666")
fig.savefig(FIG / "fig5_trend.png"); plt.close(fig)

# ------------------------------------------------------------------ F8 the reversing test: native vs machine with queue held equal
ne = sf[sf.language != "en"].copy()
ne["qband"] = pd.cut(ne.queue_at_arrival, [-1, 8, 12, 16, 999], labels=["0-8", "9-12", "13-16", "17+"])
rev = ne.pivot_table(index=["shift", "qband"], columns="translation_route", values="minutes_to_freeze",
                     aggfunc=["median", "count"], observed=True)
rev.to_csv(OUT / "F8_reversing_test.csv")
rows = []
for (s, q), r in rev.iterrows():
    rows.append({"shift": s, "queue": str(q), "machine": round(float(r[("median", "machine_translation")]), 1),
                 "native": round(float(r[("median", "native_speaker")]), 1),
                 "n_machine": int(r[("count", "machine_translation")]), "n_native": int(r[("count", "native_speaker")])})
faster = sum(r["native"] < r["machine"] for r in rows)
summary["reversing_test"] = {"file": "data/support_contacts.csv",
                             "filter": "scam and fraud, language != en; median by shift x queue band x route",
                             "cells": rows, "native_faster_in": faster, "cells_total": len(rows)}

# ------------------------------------------------------------------ cost of the decision
cand = sf[(sf.language != "en") & (sf.mt_confidence < THRESHOLD)]
weeks = 365 / 7
cost = cand.groupby(["shift", "language"]).size().unstack(fill_value=0).reindex(SHIFT_ORDER)
cost.to_csv(OUT / "cost_reports_below_threshold.csv")
already_native = int((cand.translation_route == "native_speaker").sum())
summary["cost"] = {
    "file": "data/support_contacts.csv",
    "filter": f"scam and fraud, language != en, mt_confidence < {THRESHOLD}",
    "reports_per_year": int(len(cand)), "reports_per_week": round(len(cand) / weeks, 1),
    "already_native_now": already_native,
    "assumed_minutes_per_report": NATIVE_MIN_PER_REPORT,
    "native_hours_per_week": round(len(cand) / weeks * NATIVE_MIN_PER_REPORT / 60, 1),
    "extra_native_hours_per_week": round((len(cand) - already_native) / weeks * NATIVE_MIN_PER_REPORT / 60, 1),
    "per_week_by_shift_language": {s: {LANG_NAME[l]: round(float(cost.loc[s, l]) / weeks, 1) for l in cost.columns}
                                   for s in SHIFT_ORDER},
    "share_of_all_scam_fraud": round(len(cand) / len(sf), 3),
}


# ------------------------------------------------------------------ threshold options for the slider in app.html
opts = []
mt_mis_total = int(mtr.misread_case_type.sum())
for t in [0.60, 0.65, 0.70, 0.75, 0.80, 0.85, 0.90]:
    c = sf[(sf.language != "en") & (sf.mt_confidence < t)]
    m = mtr[mtr.mt_confidence < t]
    nights = c[c["shift"] == "night"]
    opts.append({"threshold": t, "reports_per_week": round(len(c) / weeks, 1),
                 "native_hours_per_week": round(len(c) / weeks * NATIVE_MIN_PER_REPORT / 60, 1),
                 "night_reports_per_week": round(len(nights) / weeks, 1),
                 "share_of_misreads_caught": round(float(m.misread_case_type.sum() / mt_mis_total), 3),
                 "misread_rate_below": round(float(m.misread_case_type.mean()), 3) if len(m) else None})
pd.DataFrame(opts).to_csv(OUT / "threshold_options.csv", index=False)
summary["threshold_options"] = opts

# ------------------------------------------------------------------ what-if (clearly labelled estimate)
# For machine-translated reports below the line: give them the native-speaker median of the same shift and queue band.
native_med = ne[ne.translation_route == "native_speaker"].groupby(["shift", "qband"], observed=True).minutes_to_freeze.median()
wi = ne[(ne.translation_route == "machine_translation") & (ne.mt_confidence < THRESHOLD)].copy()
wi["whatif_minutes"] = [native_med.get((s, q), np.nan) for s, q in zip(wi["shift"], wi.qband)]
wi_poss = wi[wi.funds_status != "paid_out_before_report"]
now_saved = (wi_poss.funds_status == "frozen_in_time")
whatif_saved = wi_poss.whatif_minutes < wi_poss.payout_due_minutes
summary["what_if"] = {
    "label": "WHAT-IF ESTIMATE inside the synthetic world, not an observed result",
    "method": "machine-translated reports below the line get the median freeze time of native-speaker reports in the same shift and queue band",
    "reports": int(len(wi)),
    "median_now": round(float(wi.minutes_to_freeze.median()), 1),
    "median_whatif": round(float(wi.whatif_minutes.median()), 1),
    "euro_saved_now": round(float(wi_poss.amount_eur[now_saved].sum()), 0),
    "euro_saved_whatif": round(float(wi_poss.amount_eur[whatif_saved].sum()), 0),
    "night_note": "at night the native median assumes a speaker is on shift or on call",
}

# ------------------------------------------------------------------ agents (privacy: groups of 3 or more only)
ag = pd.read_csv(ROOT / "data" / "agents.csv")
grp_sizes = ag.assign(lang=ag.languages.str.split(";").str[-1]).groupby(["home_shift", "lang"]).size()
grp_sizes.to_csv(OUT / "agent_group_sizes.csv")
summary["staffing"] = {
    "file": "data/agents.csv, data/shifts.csv",
    "agents_rostered": {s: int((ag.home_shift == s).sum()) for s in SHIFT_ORDER},
    "median_agents_present": {s: float(shifts[shifts["shift"] == s].agents_on_shift.median()) for s in SHIFT_ORDER},
    "median_queue": {s: float(df[df["shift"] == s].queue_at_arrival.median()) for s in SHIFT_ORDER},
    "contacts_per_agent_shift": {s: round(float(len(df[df["shift"] == s]) / shifts[shifts["shift"] == s].agents_on_shift.sum()), 1)
                                 for s in SHIFT_ORDER},
    "privacy_rule": "No figure about fewer than 3 agents. Per-language speaker groups on a shift are 0-4 people, so no speed or queue figure is shown per speaker group or per agent.",
}

# ------------------------------------------------------------------ claims
c1 = mt.misread_case_type.mean()
summary["claims"] = {
    "C1": {"claim": "Our AI translation means every customer is understood the first time, in their own language.",
           "source": "record/firm_statements.md#FS-1 (fictitious)",
           "test": "share of machine-translated scam and fraud reports with misread_case_type = 1",
           "result": round(float(c1), 3), "n": int(len(mt)), "verdict": "Does not hold"},
    "C2": {"claim": "We freeze scam reports in under an hour, for every customer.",
           "source": "record/firm_statements.md#FS-2 (fictitious)",
           "test": "median minutes_to_freeze for all scam and fraud reports, then by group and shift",
           "overall_median": summary["hidden_figure"]["overall_median"], "verdict": "Holds on average; does not hold at night for any group"},
    "C3": {"claim": "Most of the extra delay for non-English scam reports will come from misread case types, and native-speaker handling will be clearly faster than machine translation in every shift once you compare like with like.",
           "source": "ai-log/claims_before_analysis.md (AI, 15 Dec 2026)",
           "verdict": "Holds"},
}

# ------------------------------------------------------------------ figure 6: mechanism waterfall-ish bar
fig, ax = plt.subplots(figsize=(8, 3.6))
kinds = ["read correctly", "agent override", "misread case type"]
kc = {"read correctly": "#f47230", "agent override": "#6a4ce2", "misread case type": "#ec4647"}
vals = [summary["mechanism"]["kinds"][k]["median"] for k in kinds]
ns = [summary["mechanism"]["kinds"][k]["n"] for k in kinds]
bars = ax.barh(kinds, vals, color=[kc[k] for k in kinds], height=0.55)
for b, v, n, k in zip(bars, vals, ns, kinds):
    ax.text(v + 4, b.get_y() + b.get_height() / 2,
            f"{v:.0f} min  (n={n:,}; {summary['mechanism']['kinds'][k]['share_of_extra']*100:.0f}% of extra minutes)",
            va="center", fontsize=9)
ax.set_xlim(0, max(vals) * 1.9)
ax.set_xlabel("Median minutes to freeze")
ax.set_title("Why machine translation is slower: misread case types")
fig.text(0.0, -0.06, "Synthetic data, fictitious firm. Filter: scam and fraud reports, machine translated "
         f"(n = {len(mt):,}). Extra minutes = minutes above the English average ({eng_mean:.0f}).", fontsize=8, color="#666")
fig.savefig(FIG / "fig6_mechanism.png"); plt.close(fig)

(ROOT / "summary.json").write_text(json.dumps(summary, indent=2))
# same content as a script, so the pages also work when opened from the .zip without a web server
(ROOT / "assets").mkdir(exist_ok=True)
(ROOT / "assets" / "summary.js").write_text("// generated by analysis/analysis.py from summary.json; do not edit\nwindow.SUMMARY = "
                                            + json.dumps(summary) + ";\n")
print(json.dumps({k: summary[k] for k in ["hidden_figure", "mechanism", "threshold_finding", "override_finding",
                                          "money_finding", "rare_event", "reversing_test", "cost", "what_if", "staffing"]},
                 indent=1)[:9000])
