# AI build log: problems the AI ran into (written by the AI, Claude, NOT by the student)

This is the AI's own account of where the build went wrong or got stuck on 15 December 2026. It is in the AI's
voice and is **not** part of the student's Struggle. The student's Struggle entries are written separately, without AI.

| Time (UTC) | Problem | What the AI did | Evidence |
|---|---|---|---|
| 14:06 | Could not download the FCA notice or the Taira et al. paper: this session's network blocks fca.org.uk and escholarship.org | Read both through a web-fetch tool instead; it would only return quotes under 125 characters, so the report quotes short lines only | appendix A9 |
| 14:07 | The CSO Census page had figures for Brazil and India but none for the Philippines or Nigeria | Narrowed anchor A3 to Brazil and India, and said so | `data/data_card.md` |
| 14:08 | The generator crashed: `TypeError: Expected str, got numpy.str_` in the override-wait loop | Wrapped the date in `str()` | `generate.py` line with `pd.Timestamp(str(d))` |
| 14:09 | First run gave a Tagalog misread rate of 13.4% against the 10% anchor, and Yoruba 46.6% | Changed confidence means and the misread curve centre before committing planted.md | `dead-ends/generator_first_calibration.md` |
| 14:10 | Night first-reply times came out around 90 minutes, which looked extreme | Kept them, because 4 agents on nights against a 14-contact queue is what the rules imply; recorded as planted rule P4 | `planted.md` P4 |
| 14:12 | Did not know which findings would be emergent until the analysis ran. Expected native-speaker reports to look slower in the raw average (Simpson's paradox); they did not | Reported what came out instead: the corridor effect on money saved (F5) | `analysis/outputs/F5_*.csv` |
| 14:13 | Two charts were unreadable: overlapping x labels on the threshold chart, overlapping end labels on the trend chart | Split labels over two lines; moved line labels into a legend | commit `9db3513` |
| 14:16 | Concern route showed a reached step in amber ("in progress") instead of done | Changed the step logic in `assets/voice.js`; retested | test T4, appendix A7 |
| 14:17 | At 390 px phone width the page was 401 px wide because of one table | Made tables scroll sideways on small screens | `assets/style.css` |
| 14:20 | Board memo first draft was over 700 words | Cut the limits paragraph to one line | `report/03_board_memo.md` |
| 14:25 | Could not publish: no GitHub account connected to the session | Built everything locally; saved a git bundle with full history | `tuath-remit-repo.bundle` |
| throughout | Could not confirm the exact wording of the committed Hunch from the hub | Used the 8 Dec draft wording and asked the student to check it | `HUNCH.md` |
| throughout | Wrote Tagalog, Portuguese, Hindi and Yoruba text with no native speaker to check it | Labelled every such string as unchecked on both pages | `assets/i18n.js` |
