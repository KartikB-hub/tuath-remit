# Dead end: first generator settings (15 Dec 2026)

First run of `generate.py` gave misread rates (machine translated, not overridden) of
Tagalog 13.4%, Portuguese 3.4%, Hindi 10.5%, Yoruba 46.6%. Anchor A1 (Taira et al., 2021) says about 10% of Tagalog
meaning is lost and about 6% for Spanish. Settings changed before planted.md was committed:

| Setting | First | Final |
|---|---|---|
| Confidence means pt / hi / tl / yo | 0.88 / 0.78 / 0.76 / 0.62 | 0.85 / 0.79 / 0.77 / 0.64 |
| Misread curve centre | 0.62 | 0.61 |

Result: Tagalog 11.2%, Portuguese 4.3%, Hindi 8.9%, Yoruba 39.2%.
