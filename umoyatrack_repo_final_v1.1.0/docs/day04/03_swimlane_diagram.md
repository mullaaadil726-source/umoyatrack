# Swimlane Diagram: UmoyaTrack To-Be Process

![Swimlane diagram](swimlane_diagram.png)

The diagram source is `swimlane_diagram.svg` (a vector copy of the picture).

## Lanes

| Lane | Who | Role in the system |
|---|---|---|
| Customer / Recipient | Business customers and parcel recipients | No login; uses the public tracking page |
| Clerk | Waybill capture staff | CLERK |
| Dispatch Supervisor | Assigns parcels to drivers | CLERK or ADMIN |
| Driver (phone) | Nine drivers on Android phones | DRIVER |
| UmoyaTrack (system) | The application | Automatic steps |
| Operations Manager / Finance | Management and billing | ADMIN (reports) |

## Reading the diagram

- Numbered circles match the step numbers in `02_to_be_process.md`.
- Solid arrows are the order of work. Dashed arrows are information being made available (tracking and reports).
- Yellow diamonds are decisions. Red rounded boxes are the final statuses (DELIVERED and RETURNED_TO_SENDER). Green boxes are steps the system does by itself.

## Hand-overs between lanes

| From | To | What is handed over |
|---|---|---|
| Customer to Clerk | Step 1 to 2 | The collection request and the parcel details |
| Clerk to System | Step 2 to 3 | The captured waybill for validation, numbering and fee calculation |
| System to Clerk | Step 3 to 4 | The waybill number and the fee to confirm |
| Clerk to Dispatch | Step 4 to 5 | A saved waybill without a driver |
| Dispatch to Driver | Step 5 to 6 | An assigned parcel on the driver's phone |
| Driver to System | Steps 7 to 9 | Status updates (delivered or failed) |
| System to Driver | Step 10 to 11 | Permission for a second attempt after the first failure |
| System to Customer and Management | Step 13 to 14 and 15 | Status history for tracking, and data for the reports |

## Business rules shown

- Statuses only move forward, and DELIVERED and RETURNED_TO_SENDER are final (FR-17).
- A parcel gets two delivery attempts; the second FAILED_ATTEMPT makes the system return the parcel to the sender automatically (FR-18, BR-07).
- The customer sees status only; personal information never appears on the public page (FR-22, BR-11).
