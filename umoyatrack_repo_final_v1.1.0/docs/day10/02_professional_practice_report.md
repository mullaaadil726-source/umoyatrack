# Professional Practice Report: Legal, Ethical and Professional Conduct

| Field | Detail |
|---|---|
| Author | Aadil Mulla |
| Date | Saturday 21 November 2026 (Day 10) |

## 1. Legal and regulatory duties

| Law or policy | What it means for UmoyaTrack | What was done |
|---|---|---|
| POPIA (Protection of Personal Information Act) | Collect only what is needed, protect it, keep it no longer than needed, let people have it corrected | Recipients stored in their own table; public tracking shows no personal data; role-based access; 5-year retention and anonymisation; audit log (see `03_popia_review.md`) |
| SARS record keeping | Billing records kept five years | Waybills, fees and history kept five years; only personal details are anonymised |
| Company policies UP-01 to UP-05 | Privacy and backup, documentation, coding standard, Git workflow, change control | Followed and referenced in the daily documents |
| Licences | Respect software licences | Only Flask, Werkzeug, Jinja2 and the Python standard library are used (BSD and PSF licences) |
| Intellectual property | The code and documents are the student's work for the college and the client; the Finance module belongs to Finance | `fees.py` kept in its own file and changed only through CR-001 |

## 2. Ethical practice

- **Honesty:** known defects were declared (legacy fees, R687.70 example), assumptions are marked (volumetric divisor, off-server backups), and the usability results were not made up.
- **Fairness:** the fee is shown to the clerk before saving; customers are charged the published tariff.
- **Privacy by design:** the smallest possible personal data, hidden from the public page and from drivers except what they need to deliver (name, address and phone of their own parcels).
- **Accountability:** every change records who, what and when.
- **Accessibility:** WCAG 2.1 AA targets, text with colour, large touch targets.

## 3. Use of AI tools

This project was prepared with the help of an AI assistant (Claude). The lecturer's session permits the use of AI, provided the work module is completed. The assistant drafted documents, code and tests; the student is responsible for reviewing, running, understanding and submitting them, for performing the Git steps and signatures himself, and for declaring the AI use in the final declaration (`docs/day12/04_final_declaration.md`). The student should be able to explain every part when asked.

## 4. Professional conduct and communication

| Area | Practice |
|---|---|
| Version control | Small commits with `type(scope): summary` messages; reviewed pull requests; release tags |
| Change control | CR-001 raised, assessed, tested and approved before release (UP-05) |
| Documentation | Markdown in `docs/` (UP-02), one folder per day |
| Testing | 68 automated tests; one unit test per service function (UP-03) |
| Communication | Customer notice (`04_customer_communication.md`), release notes, user guide |
| Working hours and timekeeping | Daily logbook entries with hours, signed by the supervisor |

## 5. Code of conduct

The student signs the Workplace Based Learning Code of Conduct (attendance, honesty, confidentiality, respectful behaviour, safe use of company data). All company data in this project is fictional, so no real confidential information was used.

## 6. Risks and responsibilities going forward

Before any real deployment: confirm the CR-001 rule with Finance, add HTTPS, appoint an information officer contact for POPIA queries, and run a full security scan.
