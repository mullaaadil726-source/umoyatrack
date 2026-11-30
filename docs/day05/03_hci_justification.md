# HCI Justification: UmoyaTrack

| Field | Detail |
|---|---|
| Project | UmoyaTrack |
| Author | Aadil Mulla |
| Date | Monday 16 November 2026 (Day 5) |

## 1. Users and context

| User | Device | Context | Design consequence |
|---|---|---|---|
| Clerk | Windows 11 PC | Repetitive data entry, 2,400 waybills a month | Fast, keyboard-friendly form; one page; fee shown before saving |
| Dispatch | Windows 11 PC | Needs the whole picture quickly | Search and filters; status badges |
| Driver | Android phone, Chrome, about 360 px | Outdoors, in a hurry, one hand | Large buttons, high contrast, at most three taps |
| Customer / recipient | Any phone or PC | Occasional use, no training | One field, plain language, no login |
| Operations Manager, Finance | PC | Reads reports | Clear totals; tables with exact figures |

## 2. Design principles applied (Nielsen's usability heuristics)

| Heuristic | How the design applies it |
|---|---|
| Visibility of system status | Status badge in every list and heading; saved and error messages are shown at the top of the page |
| Match with the real world | Words from the business: waybill, driver, delivered, "Delivery failed"; zones explained in plain terms |
| User control and freedom | Cancel on the capture form; fee checked before saving; back links |
| Consistency and standards | One stylesheet, one layout, the same labels in capture and search; buttons look the same everywhere |
| Error prevention | Required marks; number fields; radio buttons for zone and service; invalid status changes are not offered |
| Recognition rather than recall | Every choice visible; example waybill number beside the tracking field |
| Flexibility and efficiency | Search by number; the clerk's form needs no hidden steps |
| Minimalist design | One task per screen; driver detail shows only what is needed to deliver |
| Help users recover from errors | Error summary with links to each field; messages say what to do ("Enter a weight of 30 kg or less") |
| Help and documentation | Hints under fields; user guide on Day 10 |

## 3. Key design decisions and reasons

| Decision | Reason |
|---|---|
| Mobile-first CSS with a stacked table below 720 px | Drivers use phones; clerks can also use narrow windows (NFR-04) |
| Minimum control height of 48 px and large driver buttons | Easier to tap with gloves or one hand; meets the 44 px guideline (NFR-05) |
| Status shown as text and colour | Colour-blind users are not excluded (WCAG 1.4.1) |
| Fee preview before the Save button | Fixes the audit finding of mis-billed waybills: the clerk confirms the fee with the customer (FR-12) |
| Waybill number not an input | Duplicate numbers were an audit finding (BR-02) |
| Public tracking has no personal data | POPIA, BR-11, FR-22 |
| Final-status notice instead of hiding the buttons | The user learns why the parcel cannot change |
| Reports show a table next to every chart | Exact figures and an accessible alternative |
| No external fonts, scripts or images | Works on slow mobile data and keeps the privacy of users |

## 4. Task analysis: taps and steps

| Task | Steps | Target |
|---|---|---|
| Driver marks a parcel delivered | Open the list, tap the parcel, tap Delivered (3 taps) | At most 3 (NFR-05) |
| Customer tracks a parcel | Type the number, tap Track (2 steps) | No login |
| Clerk captures a waybill | One page with 10 fields, Calculate fee, Save | Under 3 minutes (charter objective); timed on Day 8 |

## 5. Test plan for the design

The usability test is planned for Day 8: three or four colleagues (assumed, to be arranged by the student) will complete the three tasks above on the working application. The measures are time to finish, errors and a short satisfaction question. No users have tested the prototype yet; this document is therefore a design justification, not a test result.
