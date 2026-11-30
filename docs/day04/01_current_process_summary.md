# Current Process Summary (As-Is): Umoya Express Couriers

| Field | Detail |
|---|---|
| Project | UmoyaTrack |
| Author | Aadil Mulla |
| Date | Sunday 15 November 2026 (Day 4) |
| Sources | Project brief, interview notes, internal audit findings. Steps that are not stated in those sources but follow from them are marked **Inferred** and need confirming with the stakeholders |

## 1. How the business works today

Umoya collects parcels from about 40 business customers and delivers them locally (eThekwini), regionally (KwaZulu-Natal) and nationally. About 2,400 waybills are processed a month by clerks, dispatch, nine drivers and Finance. There is no single system: work is spread over Excel workbooks, WhatsApp messages, a spreadsheet macro for pricing and the telephone.

![As-is process](as_is_process.png)

Red boxes in the diagram are the steps where the problems arise.

## 2. Current process steps

| # | Step | Who | Tool used | Source | Problem |
|---|---|---|---|---|---|
| 1 | Customer asks for a collection | Customer, clerk | Phone or email | Inferred | Nothing is recorded until a clerk types it in |
| 2 | Waybill details are typed into a workbook | Clerk | Excel, shared spreadsheets | Brief | Manual typing; no validation; many people share the same file |
| 3 | A waybill number is chosen | Clerk | Excel | Audit (duplicates) | Numbers are chosen by people, so duplicates occur in busy periods |
| 4 | The fee is calculated | Finance | Spreadsheet macro | Brief, audit | About 4% of waybills (roughly 96 a month) are billed incorrectly |
| 5 | The driver collects, transports and delivers the parcel | Driver | Vehicle, phone | Brief | Status exists only in the driver's messages |
| 6 | The driver reports status | Driver to clerk or dispatch | WhatsApp | Brief | Messages are free text; they get lost or are read late |
| 7 | Status is copied into Excel by hand | Clerk or dispatch | Excel | Inferred | Slow, error-prone, and out of date during the day |
| 8 | A failed delivery is handled | Driver, dispatch | WhatsApp, phone | Inferred (the two-attempt rule comes from the dispatch interview) | The rule is applied by memory, not by the tool |
| 9 | The customer asks where the parcel is | Customer, call-centre agent | Phone; agent searches Excel and WhatsApp | Brief | The call centre answers every tracking question by hand |
| 10 | Charges are copied to the customer bill and month-end figures are produced | Finance | Spreadsheet | Brief | Revenue per customer depends on the same error-prone data |

## 3. Problems and their effects

| Audit finding | Cause in the current process | Effect on the business |
|---|---|---|
| About 4% of waybills are billed incorrectly | Pricing is done outside the capture step, by a macro, and re-checked by hand | Lost revenue, customer disputes, rework for Finance |
| Duplicate waybill numbers in busy periods | Numbers are chosen by people in shared workbooks | Two parcels with one number; wrong parcel tracked or billed |
| Customers phone the call centre for tracking | No self-service view; status lives in WhatsApp and Excel | Call-centre workload; slow answers; customer frustration |
| Personal data in shared spreadsheets | Customer and recipient details are in files anyone with access can open | POPIA risk; no control over who sees what; no retention rule |

## 4. Additional weaknesses

- **No audit trail.** Nobody can see who changed a status or a fee, or when.
- **No backup control.** Files are copied and changed by hand; there is no tested restore.
- **Business rules depend on people.** The 30 kg limit, the two delivery attempts and the weight bands are not enforced by any tool.
- **Slow management view.** The Operations Manager has no morning summary and Finance has no ready monthly revenue per customer.
- **Driver tools.** Drivers use entry-level phones, often with gloves, and WhatsApp is the only channel they have.

## 5. Opportunities for improvement

1. One system that captures a waybill once, validates it and creates the number (removes duplicates).
2. Fee calculation inside the capture step, from one controlled routine (removes mis-billing).
3. A driver screen with big buttons that records every status change (replaces WhatsApp updates).
4. A public tracking page that uses only the waybill number (removes tracking calls and protects personal data).
5. Role-based access, a status history, daily backups and a retention rule (security and compliance).
6. Ready-made status and revenue reports for management.

## 6. Baseline measures to compare against later

| Measure | Today | Target with UmoyaTrack |
|---|---|---|
| Waybills billed incorrectly | About 4% (about 96 of 2,400 a month) | 0% on the 12 sample waybills after CR-001 |
| Duplicate waybill numbers | Occur in busy periods | 0 |
| Time to capture a waybill | Not measured | Under 3 minutes |
| Tracking enquiries answered by phone | Every enquiry | Customers can self-serve; call volume to be counted before and after (no target set in the brief) |
| Personal data protection | Shared spreadsheets | Role-based access, no personal data on the tracking page |

## 7. Items to confirm

The steps marked Inferred (steps 1, 7 and 8) should be confirmed with Thandeka and Sipho. They do not change the design: UmoyaTrack replaces steps 2 to 10 whichever way they are carried out today.
