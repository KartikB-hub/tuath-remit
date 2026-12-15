# Tuath Remit: who reads a scam report written in Tagalog?

> **Tuath Remit is a fictitious firm. All data in this repository is synthetic** (made by `generate.py`).
> The fictitious record in `record/` is written for this project and labelled. The only real sources are the
> published case (FCA Final Notice, Starling Bank Limited, 27 Sep 2024), the theories, and three anchor
> figures listed in `data/data_card.md`.

NCI MSc FinTech, H9LOCHFFT Final Project. Seat: **Head of Financial Crime**.

**The decision:** should scam and fraud reports in Tagalog, Hindi, Portuguese and Yoruba go to an agent who speaks
the language when the translation engine's confidence is below 0.75?

## Open the pages
- `index.html`: landing page for customers (three sourced claims, five languages)
- `app.html`: decision view for the Head of Financial Crime and the board (hidden figure, threshold slider, staffing, concern route)

## Recreate everything
```
pip install pandas==3.0.5 numpy==2.5.3 matplotlib
python generate.py                    # data/support_contacts.csv (80,000 rows), seed 20261208
python analysis/analysis.py           # summary.json, assets/summary.js, analysis/outputs/, figures/
python analysis/independent_check.py  # recomputes the hidden figure from raw rows without pandas
```
Tested with Python 3.13.18. To open the pages locally: `python -m http.server` then visit `http://localhost:8000/app.html`
(they also open directly from the files).

## Order of work (check the commit history)
1. `HUNCH.md`: committed hunch and second dated hunch, before any data
2. `planted.md`, `data/data_card.md`, `generate.py`: before any analysis
3. `ai-log/claims_before_analysis.md`: AI claim written down before analysis
4. `analysis/`: full-file analysis
5. pages, record and report drafts

## Folders
| Folder / file | What it holds |
|---|---|
| `data/` | synthetic tables and the data card |
| `analysis/` | analysis code, independent check, every output table |
| `figures/` | charts used in the pages and the report |
| `record/` | the fictitious record (firm statements, shift notes, customer messages) |
| `report/` | appendix, analysis report, board memo, decision record, screenshots |
| `dead-ends/` | approaches I abandoned |
| `ai-log/` | AI sessions and the AI claim tested in the appendix |
