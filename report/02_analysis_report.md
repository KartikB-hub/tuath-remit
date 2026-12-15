# Part 3. Analysis report

*Tuath Remit is a fictitious firm and all data is synthetic. I write as its Head of Financial Crime.*

## 1. My hunch and my question

My committed Hunch, written on 8 December 2026 for an earlier topic, was: *"I think complaints are closed
quickly to hit the timeliness target, so the dashboard looks healthy while vulnerable customers get fewer real
outcomes."* Later that day I moved to a new setting and wrote a second hunch: *"agents trust machine-translated
scam reports too readily. As a result, non-English speakers wait longer for their funds to be frozen, and this is
worst on night shifts when queues are long"* (`HUNCH.md`).

**My question:** should scam and fraud reports in Tagalog, Hindi, Portuguese and Yoruba go to an agent who speaks
the language when the translation engine is unsure, even though that costs more staff time?

## 2. Diagnosis: what the data shows

I worked on all 80,000 synthetic contacts and kept the 11,168 scam and fraud reports (appendix A2).

**The hidden figure (F1, observed).** The firm reports one number: a median of 50 minutes from report to freeze
(FS-4). Split three ways, English reports take a median of 46.5 minutes, reports in another language read by a native
speaker 44.6, and reports read through machine translation **58.6**. At night these become 109, 99 and **127**. So the
gap is not about language. It is about **who, or what, reads the report**. This figure is hidden from the customers,
who are told "under an hour, for every customer" (FS-2), and from agents, who see only their team's median.

![Figure 1. The hidden figure: median minutes to freeze, by group and shift (synthetic data).](../figures/fig1_hidden_figure.png)

**The mechanism (F2, observed).** Victor asked why trusting a translation would make the freeze *slower*. The answer
in my world is the **misread case type**. One in eight machine-translated reports (12.5%) was first filed as
"transfer status" or "fees". A misread report sits in the wrong queue: median 305 minutes. Misreads are only 12.5% of
reports but cause **75%** of the extra minutes. Trusting the machine does not slow the agent down; it makes them act fast
on the *wrong* case. The customer's own words show this: *"I have messaged three times, but your answer is about a
delay"* (CM-01, fictitious).

![Figure 2. Where the extra minutes come from (synthetic data).](../figures/fig6_mechanism.png)

**Where to draw the line (F3, observed).** The engine already gives each message a confidence score. Below 0.75,
28% of machine-translated reports are misread; above it, 3%. A line at 0.75 catches 87% of misreads and sends about
51 reports a week (about 26 native-speaker hours) to a person. This makes the decision an **automation threshold**, not
just a routing rule.

![Figure 3. Misread rate by translation confidence, with the proposed 0.75 line (synthetic data).](../figures/fig2_threshold.png)

**A total that misleads (F5, emergent).** All corridors together, 75% of English reports are frozen before the money
leaves, against 51% of machine-translated ones. That looks like a 24-point language penalty. But English reports
come mostly from Nigeria and India, where payout is slow, and non-English reports mostly from Brazil and the
Philippines, where money leaves within an hour. Inside each corridor the gap is about **8 points**. No line in
`planted.md` says this; it comes from language following corridor (P3) and payout speed following corridor (P14).
It tells me where minutes matter most: Brazil and the Philippines.

![Figure 4. Share of reports frozen before payout: the total and by corridor (synthetic data).](../figures/fig4_money_by_corridor.png)

**Doubt is punished (F4, emergent).** When an agent doubts a translation and asks a colleague, the report is read
correctly but frozen later (day 76 vs 44 minutes; night 161 vs 109), because the colleague may not be on shift.
And agents doubt less when busy: 21% pass reports on when the queue is short, 7% when it is long.

![Figure 5. Overrides: slower freezes, and fewer when the queue is long (synthetic data).](../figures/fig3_override.png)

**Only scale shows it (F6, emergent).** Just 49 Yoruba scam reports arrived at night all year (0.06% of rows). Their
median wait was 392 minutes, because no Yoruba speaker ever works nights and the engine is least sure of Yoruba.

**My hunch against the data.** Partly right. Non-English reports read by machine *do* wait longer, and night is worst
for them in minutes. But night is worse for **everyone** (English 109 minutes), because of staffing, not translation;
native-speaker reports are as fast as English; and the mechanism is misreading, which I had not named. My first
hunch, about closing complaints fast to hit a target, returns in a new form: the freeze-time median makes the
dashboard look healthy while careful agents are made to look slow.

**What the data cannot show.** This world shows what follows from my rules, not that real agents trust translations too
much. Before acting I would check real misread rates by language and confidence score, real native-speaker handling
times (my 30 minutes is an assumption) and real payout times. It cannot show how customers feel, or how many never report.

## 3. Theory lens

**Classical versus contemporary leadership.** *Transactional leadership* (Burns, 1978; Bass, 1985) leads through clear
targets, rewards and correction. It explains much of my setting: the 60-minute freeze target (FS-4) is a transaction, and
agents behave rationally against it. SN-04 says: *"People have learned it is safer for their numbers to trust the
machine"* (fictitious). *Adaptive leadership* (Heifetz, 1994; Heifetz, Grashow and Linsky, 2009) separates technical
problems, which experts can fix, from adaptive ones, which need people to change their habits and values. The CEO
framed translation as a technical problem: *"Automation is how we scale"* (FS-3). My evidence says it is adaptive: the
fix needs agents to be allowed to doubt, language skills to be valued, and the target to change. **Verdict:** adaptive
leadership explains my setting better. Transactional leadership explains *why* agents trust the machine, but not how to
change it, because a new target would simply be gamed in a new way.

**Culture (Schein, 2010).** At the level of **artefacts**, there is the dashboard median and the "understood the first
time" promise (FS-1). The **espoused value** is customer care in every language. The **basic assumption**, never
written down, is that *the machine is right unless proven wrong, and speed is good*. F4 is that assumption in action:
doubting the machine costs the agent. Claim C1 does not hold (12.5% misread), so the artefact contradicts the reality.

**Human factors: automation bias.** Automation bias is the habit of following an automated aid instead of watching for
its errors, and it grows with workload (Skitka, Mosier and Burdick, 1999; Parasuraman and Manzey, 2010). The specific
behaviour in my data is the override rate falling from 21% to 7% as the queue grows (F4). I planted that rule (P7), so
it is my assumption; what emerged is its cost to careful agents.

**Theory shaped a design choice.** Because automation bias is strongest under workload, I did not build a "please check
more carefully" reminder. The threshold makes the choice *for* the tired agent: the score, not the agent's spare
attention, sends the report to a native speaker. The decision view also shows misreads caught beside freeze time, so
doubt is no longer invisible.

**Limits.** These theories come mostly from Western, English-speaking workplaces and from aviation and medicine,
not from language. They say little about the extra burden on the few bilingual staff who carry this work.

## 4. The people

**Internal stakeholder: the night-shift Tagalog-speaking agent.** Their need, in their own words: *"If I am allowed to
hold the queue and read the Tagalog ones first, I would catch them. Right now that makes my freeze time look bad"*
(SN-01, fictitious). They need permission and a measure that does not punish them. **What it changed in the build:** the
decision view shows misreads caught and the cost of overrides; and it never shows a figure for "the Tagalog speaker on
nights", because on most nights that is one person (privacy rule: groups of three or more).

**External stakeholder: a care worker in Dublin sending money to Manila.** Their need: *"I just want to be understood the
first time. If there is someone who understands Tagalog, I hope they are the one who answers"* (CM-02, fictitious).
**What it changed in the build:** the concern route is offered in five languages, and a concern written in Tagalog is
read by a Tagalog-speaking language lead, **not** by the same machine translation my decision is about. If no speaker is
on shift, the status says so honestly.

**Cultural difference.** Many customers write in mixed language (Taglish, Hinglish), and the engine is least sure of it
(SN-05). CM-07 asks: *"Why do I have to write in English to be taken seriously?"* That is why the landing page and the
concern form switch language, and why I label my own translations as unchecked by a native speaker.

**The missing voice.** The family members who receive the money abroad do not speak anywhere in my record or data. They
lose the money and often know the scammer's story first. Their absence hides how scams start, and whether a faster
freeze actually reaches them.

## 5. The published case: FCA Final Notice to Starling Bank (27 September 2024)

The FCA fined Starling Bank £28,959,426. My reading is that rapid growth outran its controls. The notice says so directly:
*"Its financial crime controls, however, failed to keep pace with its growth"* (para 2.1). My claim that this was also a
leadership failure rests on para 4.28, which reports an independent review finding that *"Starling's senior management
as a whole lacked the experience and capability to effectively implement the VREQ"*. On trust in automation, para 4.43
says sanctions alerts were missing because *"The lack of alerts had been caused by a system misconfiguration"*, which
had run since 2017.

The case is about anti-money-laundering onboarding and sanctions screening, not scam reports or translation, so I do not
claim it proves my point. What it implies for my decision: (1) growth without matching control capacity is exactly my F7
(contacts up 26% from December to November with flat staff); (2) an automated tool nobody checked failed quietly for
years. My translation engine's confidence score has never been audited either, so action 2 in my memo is a monthly
check, owned by a named person.

## 6. Competitive advantage

Remittance firms compete on price and speed, which rivals copy quickly. Trust inside migrant communities is harder to
copy: it spreads by word of mouth (CM-06 mentions a brother's bad night). In resource-based terms, a culture where
language skill is valued and doubt is safe is valuable, rare and hard to imitate (Barney, 1991). The opposite also holds:
a firm that scales on automation without the people to check it builds hidden risk, as Starling's notice shows. My
change costs about 26 native-speaker hours a week. A what-if estimate inside my synthetic world (labelled, not observed)
suggests it could raise the money frozen in time on those reports from about €1.55m to €2.14m a year. The real advantage is
that customers who write in Tagalog are understood the first time.

## References

- Barney, J. (1991) 'Firm resources and sustained competitive advantage', *Journal of Management*, 17(1), pp. 99-120.
- Bass, B.M. (1985) *Leadership and Performance Beyond Expectations*. New York: Free Press.
- Burns, J.M. (1978) *Leadership*. New York: Harper & Row.
- Central Statistics Office (2023) *Census of Population 2022 Profile 5: Diversity, Migration, Ethnicity, Irish Travellers and Religion*. Cork: CSO.
- Financial Conduct Authority (2024) *Final Notice: Starling Bank Limited*, 27 September. Available at: fca.org.uk/publication/final-notices/starling-bank-limited-2024.pdf.
- Heifetz, R.A. (1994) *Leadership Without Easy Answers*. Cambridge, MA: Harvard University Press.
- Heifetz, R.A., Grashow, A. and Linsky, M. (2009) *The Practice of Adaptive Leadership*. Boston: Harvard Business Press.
- Parasuraman, R. and Manzey, D.H. (2010) 'Complacency and bias in human use of automation: an attentional integration', *Human Factors*, 52(3), pp. 381-410.
- Schein, E.H. (2010) *Organizational Culture and Leadership*. 4th edn. San Francisco: Jossey-Bass.
- Skitka, L.J., Mosier, K.L. and Burdick, M. (1999) 'Does automation bias decision-making?', *International Journal of Human-Computer Studies*, 51(5), pp. 991-1006.
- Taira, B.R., Kreger, V., Orue, A. and Diamond, L.C. (2021) 'A pragmatic assessment of Google Translate for emergency department instructions', *Journal of General Internal Medicine*, 36(11), pp. 3361-3365.
- UK Finance (2025) *Annual Fraud Report 2025* (press release). London: UK Finance.
