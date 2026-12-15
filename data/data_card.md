# Data card: Tuath Remit support contacts (SYNTHETIC)

**Tuath Remit is a fictitious firm. Every row here is synthetic.** The data shows what follows
from my rules in `planted.md`, not what real people or real agents did.

## The story
Tuath Remit (fictitious) is a Dublin app that migrant workers in Ireland use to send money home
to Brazil, India, the Philippines and Nigeria. Customers write to support in the app chat or by email,
in English, Portuguese, Hindi, Tagalog or Yoruba. Today every non-English message is machine
translated, unless an agent who speaks that language happens to pick it up. When a customer
reports a scam, the team must **freeze** the transfer before the money is paid out.

I am the Head of Financial Crime. My decision: should scam and fraud reports in other languages,
when the translation engine is unsure, go to a native-speaking agent instead of being read
through machine translation?

## How to recreate the files
```
python generate.py        # seed = 20261208, fixed in the script
```
Tested with **Python 3.13.18, pandas 3.0.5, numpy 2.5.3**. Same versions give the same file.
Runtime about 6 seconds.

## Tables (all synthetic)

| File | Rows | Columns | One row is |
|---|---|---|---|
| `support_contacts.csv` (main table) | 80,000 | 25 | one customer contact, 1 Dec 2025 to 30 Nov 2026 |
| `shifts.csv` | 1,095 | 7 | one date x shift (365 days x 3 shifts) |
| `agents.csv` | 40 | 4 | one synthetic agent (id, home shift, languages, days off) |

## Base mixes (not group differences, so they live here and not in planted.md)
- Corridor: Brazil 32%, India 26%, Philippines 24%, Nigeria 18% (before the night rule P2).
- Case type: transfer status 34%, fees and FX 12%, account access 14%, ID documents 13%,
  scam report 10%, unauthorised payment 4%, other 13%.
- Channel: in-app chat 80%, email 20%.
- Arrival hour weights (00 to 23): 3, 2.5, 2, 1.5, 1.5, 2, 3, 4, 5, 5, 5, 5, 6, 6, 5, 5, 6, 7, 8, 9, 9, 9, 7, 5.

## Three anchors (real published figures)

| # | Real figure | Source | How it anchors my world | Check in my data |
|---|---|---|---|---|
| A1 | Google Translate kept the meaning of **90% of Tagalog** sentences and **94% of Spanish** sentences (so about 10% and 6% lost). | Taira, B.R., Kreger, V., Orue, A. and Diamond, L.C. (2021) 'A Pragmatic Assessment of Google Translate for Emergency Department Instructions', *Journal of General Internal Medicine*, 36(11), pp. 3361-3365, Table 2. doi:10.1007/s11606-021-06666-z | Sets the misread rate for machine-translated reports (P5, P8). Tagalog near 10%; Portuguese (a Romance language like Spanish) near 6% or below. | Misread rate, MT reads not overridden, all case types: Tagalog **11.2%**, Portuguese **4.3%** (see `analysis/outputs/anchor_check.csv`) |
| A2 | UK APP scam losses in 2024: **£450.7 million** across **under 186,000 cases** (about £2,420 per case, about €2,800). | UK Finance (2025) *Annual Fraud Report 2025*, press release, 'Fraud report 2025'. ukfinance.org.uk/news-and-insight/press-release/fraud-report-2025-press-release | Sets the amount per scam or fraud report (P13). Ireland has no matching per-case figure, so I use the closest published market. | Mean amount per scam/fraud report: **€2,627** |
| A3 | **631,785** non-Irish citizens lived in Ireland in April 2022; **27,338** were Brazilian; India and Brazil were the top two origins of new arrivals in the year before. | Central Statistics Office (2023) *Census of Population 2022 Profile 5: Diversity, Migration, Ethnicity, Irish Travellers and Religion*, Citizenship and Key findings pages. cso.ie | Sets the corridor order: Brazil the largest, then India (base mix above). | Brazil 32%, India 26% of contacts |

These anchors make the world believable. They do not make it real.

## Data dictionary: support_contacts.csv

| Column | Meaning |
|---|---|
| contact_id | TR-000001 to TR-080000, in time order |
| created_at | When the contact arrived (Irish time). The freeze clock starts here. |
| shift | day (08-16), evening (16-24), night (00-08) |
| hour | hour of arrival, 0 to 23 |
| channel | in_app_chat or email |
| corridor | where the money goes: BR, IN, PH, NG |
| language | language the customer wrote in: en, pt, hi, tl, yo |
| first_case_type | the case type the first agent chose |
| final_case_type | the case type after review (the true one in this world) |
| misread_case_type | 1 if first and final case type differ |
| translation_route | how the report was first read: english, machine_translation, native_speaker |
| mt_confidence | translation engine confidence 0 to 1 (non-English only; scored on arrival for every non-English message) |
| agent_override | 1 if the agent doubted the machine translation and passed it to a native speaker |
| reassignments | number of times the case moved to another agent or queue |
| queue_at_arrival | open contacts waiting when this one arrived |
| agents_on_shift | agents working that shift |
| speakers_of_language_on_shift | agents on shift who speak the customer's language (non-English only) |
| handler_agent_id | synthetic agent who finished the case (never shown for groups under 3) |
| handler_speaks_language | 1 if that agent speaks the customer's language |
| minutes_to_first_response | minutes to the first agent reply |
| minutes_to_freeze | scam and fraud only: minutes from created_at to the freeze |
| amount_eur | scam and fraud only: money sent to the scammer |
| payout_due_minutes | scam and fraud only: minutes after the report until the money left (0 = already gone) |
| funds_status | frozen_in_time, paid_out_before_freeze, paid_out_before_report |
| customer_followups | follow-up messages the customer sent while waiting |

## Generator tuning (before planted.md was committed)
I tuned two settings so the world matched anchor A1: translation confidence means and the
misread curve centre (0.62 to 0.61). First try gave Tagalog 13.4% and Portuguese 3.4%; final gives
11.2% and 4.3%. This was a check of the generator, not analysis.

## Privacy
No real person is in this data. Agent ids are synthetic. Even so, figures about agents are only
shown for groups of three or more, because in this world some language groups on a shift are
one person (for example, there is one Tagalog speaker on the night roster).
