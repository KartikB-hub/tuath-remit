"""
generate.py  --  builds the SYNTHETIC world of Tuath Remit (a FICTITIOUS firm).

Nothing in the output files is real. Every row is made by the rules below.
Every rule that makes one group, period or case type differ from another
is listed in planted.md (with the same rule numbers P1, P2, ...).

Recreate the data exactly:
    python generate.py            # seed 20261208 is fixed below
Outputs (in data/):
    support_contacts.csv   main table, 80,000 rows (one row = one customer contact)
    agents.csv             40 synthetic agents: home shift, languages, working days
    shifts.csv             one row per date x shift: staff on shift, speakers per language
"""
import numpy as np
import pandas as pd
from pathlib import Path

SEED = 20261208                     # fixed seed (the date of my second hunch)
N_ROWS = 80_000
START = pd.Timestamp("2025-12-01")  # 12 months: 1 Dec 2025 to 30 Nov 2026
DAYS = 365
OUT = Path(__file__).parent / "data"

rng = np.random.default_rng(SEED)

LANGS = ["en", "pt", "hi", "tl", "yo"]          # English, Portuguese, Hindi, Tagalog, Yoruba
CORRIDORS = ["BR", "IN", "PH", "NG"]
SHIFTS = ["day", "evening", "night"]            # day 08-16, evening 16-24, night 00-08 (Irish time)


def shift_of(hour):
    if hour < 8:
        return "night"
    if hour < 16:
        return "day"
    return "evening"


# ---------------------------------------------------------------- agents (P10)
# home shift -> how many agents speak each language (everyone speaks English)
ROSTER = {
    "day":     {"total": 16, "pt": 4, "hi": 2, "tl": 1, "yo": 1},
    "evening": {"total": 18, "pt": 4, "hi": 3, "tl": 2, "yo": 1},
    "night":   {"total": 6,  "pt": 1, "hi": 1, "tl": 1, "yo": 0},
}
agents = []
k = 0
for sh, r in ROSTER.items():
    langs = []
    for lg in ["pt", "hi", "tl", "yo"]:
        langs += [lg] * r[lg]
    langs += ["en"] * (r["total"] - len(langs))
    for i, lg in enumerate(langs):
        k += 1
        off = (k * 3) % 7                     # each agent works 5 days in 7 (two days off in a row)
        days_off = [off, (off + 1) % 7]
        agents.append({"agent_id": f"A{k:03d}", "home_shift": sh,
                       "languages": "en" if lg == "en" else f"en;{lg}",
                       "days_off": f"{days_off[0]};{days_off[1]}"})
agents = pd.DataFrame(agents)

# ---------------------------------------------------------------- shifts (P10, P11)
dates = pd.date_range(START, periods=DAYS, freq="D")
shift_rows = []
on_shift = {}   # (date, shift) -> list of agent rows present
for d in dates:
    for sh in SHIFTS:
        pool = agents[agents.home_shift == sh]
        present = []
        for _, a in pool.iterrows():
            off = [int(x) for x in a.days_off.split(";")]
            if d.dayofweek in off:
                continue
            if rng.random() < 0.08:            # P11 absence: 8% chance an agent is off sick / on leave
                continue
            present.append(a)
        on_shift[(d, sh)] = present
        row = {"date": d.date().isoformat(), "shift": sh, "agents_on_shift": len(present)}
        for lg in ["pt", "hi", "tl", "yo"]:
            row[f"speakers_{lg}"] = sum(lg in a.languages for a in present)
        shift_rows.append(row)
shifts = pd.DataFrame(shift_rows)

# ---------------------------------------------------------------- arrivals (P1, P2)
hour_w = np.array([3, 2.5, 2, 1.5, 1.5, 2, 3, 4,          # night 00-07
                   5, 5, 5, 5, 6, 6, 5, 5,                # day 08-15
                   6, 7, 8, 9, 9, 9, 7, 5], float)        # evening 16-23
day_index = np.arange(DAYS)
day_w = 1 + 0.30 * day_index / (DAYS - 1)                 # P1 volume grows 30% over the year, staff do not
day_w = day_w / day_w.sum()

day_pick = rng.choice(DAYS, size=N_ROWS, p=day_w)
hour_pick = rng.choice(24, size=N_ROWS, p=hour_w / hour_w.sum())
minute_pick = rng.integers(0, 60, N_ROWS)
second_pick = rng.integers(0, 60, N_ROWS)
created = (START + pd.to_timedelta(day_pick, "D") + pd.to_timedelta(hour_pick, "h")
           + pd.to_timedelta(minute_pick, "m") + pd.to_timedelta(second_pick, "s"))
order = np.argsort(created.values)
created = created[order]
day_pick, hour_pick = day_pick[order], hour_pick[order]
shift_arr = np.array([shift_of(h) for h in hour_pick])

# ---------------------------------------------------------------- corridor and language (P2, P3)
base_corr = np.array([0.32, 0.26, 0.24, 0.18])           # BR, IN, PH, NG  (data card: base mix)
corridor = np.empty(N_ROWS, dtype=object)
for sh in SHIFTS:
    m = shift_arr == sh
    p = base_corr.copy()
    if sh == "night":
        p[2] *= 2.0                                       # P2 PH corridor (care workers on nights) doubles at night
    p = p / p.sum()
    corridor[m] = rng.choice(CORRIDORS, size=m.sum(), p=p)

LANG_MIX = {"BR": {"pt": 0.78, "en": 0.22},               # P3 language depends on corridor
            "IN": {"hi": 0.45, "en": 0.55},
            "PH": {"tl": 0.60, "en": 0.40},
            "NG": {"yo": 0.15, "en": 0.85}}
language = np.empty(N_ROWS, dtype=object)
for c, mix in LANG_MIX.items():
    m = corridor == c
    language[m] = rng.choice(list(mix), size=m.sum(), p=list(mix.values()))

# ---------------------------------------------------------------- case type (base mix in data card)
CASES = ["transfer_status", "fees_fx", "account_access", "id_documents",
         "scam_report", "unauthorised_payment", "other"]
case_p = np.array([0.34, 0.12, 0.14, 0.13, 0.10, 0.04, 0.13])
final_case = rng.choice(CASES, size=N_ROWS, p=case_p)
is_sf = np.isin(final_case, ["scam_report", "unauthorised_payment"])

channel = rng.choice(["in_app_chat", "email"], size=N_ROWS, p=[0.8, 0.2])

# ---------------------------------------------------------------- staffing per contact (P4)
agents_on = np.zeros(N_ROWS, int)
speakers_lang = np.zeros(N_ROWS, int)
present_lookup = {}
for (d, sh), pres in on_shift.items():
    present_lookup[(d.date().isoformat(), sh)] = pres
date_str = np.array([(START + pd.Timedelta(days=int(x))).date().isoformat() for x in day_pick])
for i in range(N_ROWS):
    pres = present_lookup[(date_str[i], shift_arr[i])]
    agents_on[i] = len(pres)
    if language[i] != "en":
        speakers_lang[i] = sum(language[i] in a.languages for a in pres)

# arrivals in the same date-hour -> queue at arrival (P4)
dh = pd.Series(date_str).astype(str) + "_" + pd.Series(hour_pick).astype(str)
arrivals_hour = dh.map(dh.value_counts()).to_numpy()
queue = rng.poisson(10 * arrivals_hour / np.maximum(agents_on, 1))

# minutes until an agent first replies: grows with queue per agent (P4)
first_resp = queue * 25 / np.maximum(agents_on, 1) * rng.lognormal(0, 0.35, N_ROWS) + rng.uniform(1, 4, N_ROWS)

# ---------------------------------------------------------------- translation (P5, P6)
MT_MEAN = {"pt": 0.85, "hi": 0.79, "tl": 0.77, "yo": 0.64}   # P5 engine confidence by language
conf = np.full(N_ROWS, np.nan)
for lg, mu in MT_MEAN.items():
    m = language == lg
    mu_i = np.where(is_sf[m], mu - 0.05, mu)                   # P5 scam/fraud text scores 0.05 lower
    kappa = 25
    conf[m] = rng.beta(mu_i * kappa, (1 - mu_i) * kappa)
conf = np.round(conf, 3)

# who first reads a non-English contact (P6): a speaker of that language picks it up
# with a chance that grows with the share of speakers on shift; otherwise machine translation
non_en = language != "en"
p_native = np.minimum(0.85, 2.0 * speakers_lang / np.maximum(agents_on, 1))
route = np.where(~non_en, "english",
                 np.where(rng.random(N_ROWS) < p_native, "native_speaker", "machine_translation"))

# ---------------------------------------------------------------- override (P7)
mt = route == "machine_translation"
p_override = np.clip(1.4 * (0.95 - np.nan_to_num(conf, nan=1)), 0, 0.7) * np.exp(-queue / 15)
override = mt & (rng.random(N_ROWS) < p_override)

# ---------------------------------------------------------------- misread case type (P8)
p_mis = np.full(N_ROWS, 0.02)                                   # English and native: 2% human misread
mt_read = mt & ~override
p_mis[mt_read] = 0.02 + 0.9 / (1 + np.exp((conf[mt_read] - 0.61) / 0.05))
p_mis[route == "native_speaker"] = 0.025
misread = rng.random(N_ROWS) < p_mis

first_case = final_case.copy().astype(object)
WRONG = {"scam_report": (["transfer_status", "fees_fx"], [0.7, 0.3]),
         "unauthorised_payment": (["account_access", "transfer_status"], [0.7, 0.3])}
for i in np.where(misread)[0]:
    fc = final_case[i]
    if fc in WRONG:
        first_case[i] = rng.choice(WRONG[fc][0], p=WRONG[fc][1])
    else:
        others = [c for c in CASES if c != fc and c not in ("scam_report", "unauthorised_payment")]
        first_case[i] = rng.choice(others)

reassign = misread.astype(int) + override.astype(int)

# ---------------------------------------------------------------- handling and freeze clock (P9, P12)
# Clock: minutes from the report arriving (created_at) to the freeze being logged on the transfer.
handle_med = np.where(route == "english", 14, np.where(route == "native_speaker", 13, 16))   # P9
handle = rng.lognormal(np.log(handle_med), 0.4)
extra = np.zeros(N_ROWS)

# P9 misread: the case sits in the wrong queue until someone notices
mis_delay = rng.lognormal(np.log(150), 0.6, N_ROWS) * (1 + queue / 20)
extra += np.where(misread, mis_delay, 0)

# P12 override: find a speaker on shift (about 25 min) or wait for the next shift that has one
ov_wait = np.zeros(N_ROWS)
for i in np.where(override)[0]:
    if speakers_lang[i] > 0:
        ov_wait[i] = rng.lognormal(np.log(25), 0.4)
    else:
        t = created[i]
        # walk forward shift by shift until a speaker of the language is present
        d, sh = date_str[i], shift_arr[i]
        nxt = {"night": ("day", 0, 8), "day": ("evening", 0, 16), "evening": ("night", 1, 0)}
        cur_d = pd.Timestamp(str(d))
        found = None
        for _ in range(9):
            sh2, add, hr = nxt[sh]
            cur_d = cur_d + pd.Timedelta(days=add)
            key = (cur_d.date().isoformat(), sh2)
            if key not in present_lookup:
                break
            if any(language[i] in a.languages for a in present_lookup[key]):
                found = cur_d + pd.Timedelta(hours=hr)
                break
            sh = sh2
        if found is None:
            found = t + pd.Timedelta(hours=24)
        ov_wait[i] = (found - t).total_seconds() / 60 + rng.lognormal(np.log(20), 0.4)
extra += ov_wait

minutes_to_freeze = np.where(is_sf, first_resp + handle + extra, np.nan)
minutes_to_freeze = np.round(minutes_to_freeze, 1)

# ---------------------------------------------------------------- money (P13, P14)
amount = np.where(is_sf, np.round(rng.lognormal(np.log(1000), 1.4, N_ROWS), 2), np.nan)   # P13
PAYOUT_MED = {"PH": 60, "BR": 40, "IN": 150, "NG": 300}                                  # P14
payout_due = np.full(N_ROWS, np.nan)
for c, med in PAYOUT_MED.items():
    m = (corridor == c) & is_sf
    payout_due[m] = rng.lognormal(np.log(med), 0.9, m.sum())
already_out = is_sf & (rng.random(N_ROWS) < 0.35)                 # P14 35% already paid out when reported
payout_due[already_out] = 0
payout_due = np.round(payout_due, 1)

funds_status = np.where(~is_sf, "",
                np.where(already_out, "paid_out_before_report",
                np.where(minutes_to_freeze < payout_due, "frozen_in_time", "paid_out_before_freeze")))

# P15 customer chases: more follow-up messages the longer they wait
chasers = np.where(is_sf, rng.poisson(np.nan_to_num(minutes_to_freeze, nan=0) / 60), rng.poisson(0.3, N_ROWS))
chasers = np.minimum(chasers, 15)

# ---------------------------------------------------------------- final handler (agent id)
handler = np.empty(N_ROWS, dtype=object)
handler_speaks = np.zeros(N_ROWS, bool)
for i in range(N_ROWS):
    pres = present_lookup[(date_str[i], shift_arr[i])]
    if not pres:
        handler[i] = ""
        continue
    if route[i] == "native_speaker" or (override[i] and speakers_lang[i] > 0):
        cands = [a for a in pres if language[i] in a.languages] or pres
    else:
        cands = pres
    a = cands[rng.integers(len(cands))]
    handler[i] = a.agent_id
    handler_speaks[i] = (language[i] == "en") or (language[i] in a.languages)

df = pd.DataFrame({
    "contact_id": [f"TR-{i+1:06d}" for i in range(N_ROWS)],
    "created_at": created.strftime("%Y-%m-%d %H:%M:%S"),
    "shift": shift_arr,
    "hour": hour_pick,
    "channel": channel,
    "corridor": corridor,
    "language": language,
    "first_case_type": first_case,
    "final_case_type": final_case,
    "misread_case_type": misread.astype(int),
    "translation_route": route,
    "mt_confidence": conf,
    "agent_override": override.astype(int),
    "reassignments": reassign,
    "queue_at_arrival": queue,
    "agents_on_shift": agents_on,
    "speakers_of_language_on_shift": np.where(non_en, speakers_lang, np.nan),
    "handler_agent_id": handler,
    "handler_speaks_language": handler_speaks.astype(int),
    "minutes_to_first_response": np.round(first_resp, 1),
    "minutes_to_freeze": minutes_to_freeze,
    "amount_eur": amount,
    "payout_due_minutes": payout_due,
    "funds_status": funds_status,
    "customer_followups": chasers,
})
df["speakers_of_language_on_shift"] = df["speakers_of_language_on_shift"].astype("Int64")

OUT.mkdir(exist_ok=True)
df.to_csv(OUT / "support_contacts.csv", index=False)
agents.to_csv(OUT / "agents.csv", index=False)
shifts.to_csv(OUT / "shifts.csv", index=False)
print(f"support_contacts.csv: {len(df):,} rows x {df.shape[1]} columns")
print(f"agents.csv: {len(agents)} rows; shifts.csv: {len(shifts)} rows")
