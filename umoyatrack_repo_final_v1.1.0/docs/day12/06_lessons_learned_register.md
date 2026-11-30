# Lessons Learned Register

| Field | Detail |
|---|---|
| Project | UmoyaTrack |
| Author | Aadil Mulla |
| Date | Monday 23 November 2026 (Day 12) |

| # | Area | What happened | Lesson | Recommendation | Owner |
|---|---|---|---|---|---|
| 1 | Requirements | The brief did not state the CR-001 chargeable-weight rule | A missing rule must be asked for early and any assumption written down | Get the rule in writing from Finance before building | Developer, Finance |
| 2 | Legacy code | `fees.py` had four defects but had to be called unchanged in v1.0.0 | Isolate legacy code behind one adapter so a later fix touches one place | Keep adapters for every external or legacy module | Developer |
| 3 | Testing | Tests written from the Tariff Policy before the fix found all four defects and gave before/after evidence | Write tests from the business rule, not from the code | Keep `tests/test_fees.py` as the Finance acceptance test | Developer |
| 4 | Data | Waybill numbers from a sequence table inside one transaction prevented duplicates | Put uniqueness in the database and in a transaction | Keep the unique constraint and the transaction | Developer |
| 5 | Bug | A sequence name typed in lower case instead of upper case stopped capture on the first run | Small naming mistakes appear quickly when tests start early | Test each new feature on the day it is written | Developer |
| 6 | Security and privacy | Separating recipient data and using a public view made the privacy rule easy to test | Design privacy into the database, not just the pages | Keep the view and the retention routine | Developer |
| 7 | UX | Driver buttons showing only allowed actions avoided errors | Prevent mistakes instead of explaining them afterwards | Reuse the pattern for other roles | Developer |
| 8 | Usability | User testing came late | Test the prototype with users before building | Run a quick prototype test on Day 5 next time | Developer |
| 9 | Change control | The backup, impact assessment and rollback plan made CR-001 low risk | Follow the change procedure even for small changes | Keep UP-05 for every change | Operations |
| 10 | Deployment | HTTPS and off-server backups were documented only | A project is not finished until it runs in the target environment | Schedule deployment with IT | IT |
| 11 | Process | Time pressure at the end | Plan the evidence and the signatures from the start | Collect evidence daily | Developer |
