# Demo Script (about 7 minutes)

Record your screen and your voice. Prepare: a fresh database, passwords set, application running, one browser window with phone view (press F12, then the phone icon) for the driver.

| Time | Do | Say |
|---|---|---|
| 0:00 | Show the GitHub repository page | "I am Aadil Mulla. This is UmoyaTrack for Umoya Express Couriers. The code, branches and pull requests are in this public repository." |
| 0:30 | Show the log in and the failed login | "Staff log in with a username and password stored as salted hashes. A wrong password gives a general message and five failures lock the account." |
| 1:00 | Log in as clerk01; capture a waybill (kg 20, National, Economy, 60 x 50 x 40) | "The clerk captures one form. The system creates the waybill number and shows the fee before saving: R598.00, because the chargeable weight is the volumetric 24 kg (CR-001)." |
| 2:00 | Try 31.5 kg | "Parcels over 30 kg are refused with a clear message." |
| 2:30 | Save, assign driver D03, open the detail page | "The number is unique, the history has the first status, and the driver now sees the parcel." |
| 3:15 | Phone view, log in as driver_d03; open a parcel; Delivery failed; Out for delivery; Delivery failed | "Drivers see only their parcels and only the allowed buttons. After the second failed attempt the system returns the parcel to the sender automatically." |
| 4:15 | Public tracking page for the parcel | "Customers can track with the number. Only status and times are shown, no personal data." |
| 4:45 | Admin: status summary and revenue (2026-11), CSV | "Managers see the status summary and revenue per customer." |
| 5:15 | Show `docs/day08/04_security_review.md` and the CSRF/role refusals (403 page for a clerk opening Reports) | "Security controls: salted hashes, roles checked on the server, CSRF tokens, parameterised SQL, escaped output, audit log." |
| 5:30 | Terminal: `python -m unittest discover -s tests -t .` | "68 automated tests pass." |
| 6:00 | Show `docs/day09/04_fee_recalculation_report.md` and `test_results_before_fix.txt` | "Change request CR-001 fixed four defects in the legacy fee module and changed the chargeable weight. Before the fix 32 checks failed; after it all pass." |
| 6:30 | Show `docs/day10/01_installation_guide.md` (Nginx, Gunicorn, cron backups) and `docs/day09/backup_evidence.txt` | "Deployment evidence: the installation steps, backup with integrity check, and the release tag." |
| 6:50 | Show the README and the release v1.1.0 | "Everything is documented, tagged and ready for handover. Thank you." |

Tips: speak slowly, keep the window large, do a rehearsal first, and keep the video under 10 minutes. Mention honestly that this is a simulated project and that AI tools helped with the preparation.
