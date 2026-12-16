# Part 5. Decision record

*Tuath Remit is fictitious; data is synthetic.*

**D1. Topic (8 Dec, recorded 15 Dec).** *Options:* complaint targets at a typical payments app with open CFPB data;
or scam reports and machine translation at the fictitious Tuath Remit. *Criteria:* a clear human-factors question I
could defend in a viva. *What decided it:* the CFPB topic was the obvious one; the translation question had a sharper
human core (who reads a scam report in Tagalog). Victor approved it (10 Dec); my first hunch stays committed, so
`HUNCH.md` keeps both. *Would have changed my mind:* Victor saying a fictitious world was too weak as evidence.

**D2. Dataset: synthetic only; dropped the World Bank table (15 Dec).** *Options:* keep World Bank Remittance Prices
Worldwide beside the synthetic table, or go fully synthetic. *Criteria:* every table must feed a finding, the hidden
figure or an anchor. *What decided it:* Victor's note that remittance prices say nothing about scam handling. Prices fed
none of my findings. *Would have changed my mind:* a public table on scam reports or payout times by corridor; I found none.

**D3. Routing rule or threshold.** *Options:* send all non-English scam reports to native speakers, or only those below
a confidence score. *Criteria:* catch most misreads at a cost the rota can carry. *What decided it:* F3: below 0.75 the
misread rate is 28%, above it 3%; the 0.75 line catches 87% of misreads for about 26 hours a week, while a 0.90 line
needs 56 hours for little more. *Would have changed my mind:* misreads spread evenly across scores.

**D4. Design choice: who reads a concern on the voice route.** *Options:* pass concerns through the same machine
translation, or have a native-speaking language lead read the original words. *Criteria:* the route must not repeat the
harm it reports. *What decided it:* Victor's question, "does it go through the same machine translation your decision is
about?", and CM-02's need to be understood the first time. Financial Crime also sees it because they own the freeze.
*Would have changed my mind:* too few language leads to answer within a day.

**D5. Theory choice.** *Options:* the AI suggested Fiedler's contingency model against adaptive leadership, with
Martin's three perspectives. I chose transactional against adaptive leadership, with Schein. *What decided it:* the
freeze-time target (FS-4) and SN-04 are a transaction I can point to; Schein fits the gap between FS-1 and the 12.5%
misread rate. *Would have changed my mind:* evidence that night leaders' style, not the target, drove override rates.

**D6. Stakeholder request changed: SN-03.** *Options:* accept "every non-English message to a native speaker"; refuse;
or narrow it. *Criteria:* serve the need (stop guessing on cases that matter) within 40 agents. *What decided it:* that
would mean about 43,000 contacts a year. I narrowed it to scam and fraud reports below 0.75. *Would have changed my mind:*
misreads causing real harm in other case types too.

**D7. AI suggestion rejected: the two-way split.** The AI's first proposal (8 Dec) compared "machine-translated" against
"English/native-handled". Victor showed that mixes language and handling. *What decided it:* three groups showed that
native-speaker reports are as fast as English, so the gap is translation, not language. *Would have changed my mind:*
nothing; the two-way split hid the main finding.

**D8. Night cover.** *Options:* the rule at night with no cover, by day only, or with on-call cover. *Criteria:* never make
a night report slower than today. *What decided it:* F4: an override at night without a speaker waits for the morning
(161 vs 109 minutes). *Would have changed my mind:* night volume too small to matter; it is about 9 reports a week.

## How I decide

In my case, there were three primary decisions: Firstly – from intuition: I asked for a more unusual topic and chose the translation question since the human angle was very clear for me. Secondly – when other people noticed my mistakes: Victor's comments defined three aspects that would not be changed by me independently: firstly, my first hunch was kept, secondly, I divided hidden figure into three parts and removed World Bank's table from the paper. Thirdly, all data questions such as 0.75 threshold, the night shift and narrow down of team lead's request were decided based on numbers. AI did most of the building (data, code and pages), but when I received predictions, I tested them: C3's prediction was confirmed and the two-way split was refused.

There is one bias that I detected: initially, my intuition suggested that machine translation was slower at night shifts. Initially, I focused on the night bar of machine translation (127 min): thus, my hypothesis seemed proved. However, then I noticed that my English time at night was 109: night is slow for everybody since only about four agents work the night shift. It was a confirmation bias since I needed numbers that would confirm rather than check my hunch.
