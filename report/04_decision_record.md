# Part 5. Decision record

*Tuath Remit is fictitious; data is synthetic.*

**D1. Topic (8 Dec, recorded 15 Dec).** *Options:* complaint targets at a typical payments app with open CFPB data;
or scam reports and machine translation at the fictitious Tuath Remit. *Criteria:* a clear human-factors question, a
voice I could build for, and something I could defend in a viva. *What decided it:* the CFPB topic was the obvious one;
the translation question had a sharper human core (who reads a scam report in Tagalog). Victor's feedback (10 Dec)
confirmed it, and told me my first hunch stays as my committed Hunch, so `HUNCH.md` keeps both. *Would have changed my
mind:* if Victor had said a fully fictitious world was too weak as evidence.

**D2. Dataset: synthetic only; dropped the World Bank table (15 Dec).** *Options:* keep World Bank Remittance Prices
Worldwide beside the synthetic table, or go fully synthetic. *Criteria:* every table must feed a finding, the hidden
figure or an anchor. *What decided it:* Victor's note that remittance prices say nothing about scam handling, and that
Irish sending corridors could not be confirmed. Prices fed none of my findings. *Would have changed my mind:* a public
table on scam reports or payout times by corridor; I found none.

**D3. Routing rule or threshold.** *Options:* send all non-English scam reports to native speakers (a routing rule), or
only those below a confidence score. *Criteria:* catch most misreads at a cost the rota can carry. *What decided it:* F3:
below 0.75 the misread rate is 28%, above it 3%; the 0.75 line catches 87% of misreads for about 26 hours a week, while
"all" needs about 56 hours (0.90 line) for little more. *Would have changed my mind:* if misreads were spread evenly across
scores, the score would be useless and a routing rule would be the only option.

**D4. Design choice: who reads a concern on the voice route.** *Options:* pass concerns through the same machine
translation; or have a native-speaking language lead read the original words. *Criteria:* the route must not repeat the
harm it reports. *What decided it:* Victor's question, "does it go through the same machine translation your decision is
about?", and CM-02's need to be understood the first time. Financial Crime also sees it because they own the freeze; the
agent who handled the case does not judge a concern about their own work. *Would have changed my mind:* evidence that
language leads were too few to answer within a day.

**D5. Theory choice.** *Options:* the AI suggested Fiedler's contingency model against adaptive leadership, with
Martin's three perspectives. I chose transactional against adaptive leadership, with Schein. *Criteria:* the theory must
point at a specific line of evidence. *What decided it:* the freeze-time target (FS-4) and SN-04 are a transaction I can
point to; Schein's levels fit the gap between FS-1 and the 12.5% misread rate. *Would have changed my mind:* evidence that
night leaders' style, not the target, drove override rates.

**D6. Stakeholder request changed: SN-03.** *Options:* accept "every non-English message to a native speaker"; refuse;
or narrow it. *Criteria:* serve the need (stop guessing on cases that matter) within 40 agents. *What decided it:* that
would mean about 43,000 contacts a year. I narrowed it to scam and fraud reports below 0.75. *Would have changed my mind:*
misreads causing real harm in other case types too.

**D7. AI suggestion rejected: the two-way split.** *Options:* the AI's first proposal (8 Dec) compared
"machine-translated" against "English/native-handled". Victor showed that mixes language and handling. *What decided it:*
I used three groups; this showed that native-speaker reports are as fast as English, so the gap is translation, not
language. *Would have changed my mind:* nothing; the two-way split hid the main finding.

**D8. Night cover.** *Options:* apply the rule at night with no cover; apply it only by day; or buy on-call cover.
*Criteria:* never make a night report slower than today. *What decided it:* F4: an override at night without a speaker
waits for the morning (161 vs 109 minutes). *Would have changed my mind:* if night scam volume were too small to matter; it
is about 9 reports a week below the line.

## How I decide

Looking back at the eight decisions above, I mostly decided in three steps. I started from instinct: I asked for a topic
that was less obvious than consumer complaints, and I picked the translation question because the human story was
clear to me. Then other people corrected me: Victor's feedback decided three things I would not have changed alone,
keeping my first hunch, splitting the hidden figure three ways, and dropping the World Bank table. Last came the data:
the 0.75 line, night cover and narrowing the team lead's request were all settled by numbers I could point to. AI did
most of the building, but I treated what it said as a claim to test, not an answer. Its prediction (C3) was tested
like any other claim, and its first two-way split was rejected.

**One bias I caught in myself.** My hunch blamed night shifts on
translation. When I first saw the hidden figure I looked only at the orange night bar (127 minutes) and felt proved
right. Then I saw the blue English bar at night was 109 minutes: night is slow for everyone, mainly because only about
four agents work it. That was confirmation bias. I was looking for the number that agreed with my hunch, not the one
that tested it. Since then I check the comparison group first.
