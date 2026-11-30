# Prototype Screens: UmoyaTrack

| Field | Detail |
|---|---|
| Project | UmoyaTrack |
| Author | Aadil Mulla |
| Date | Monday 16 November 2026 (Day 5) |
| Location | `docs/day05/prototype/` (open `index.html` in a browser) |

The prototype is plain HTML and CSS with fictional sample data from the Day 3 database (waybills UMY-000001 to UMY-000012). It is clickable but does not save anything. It is generated from the database so the figures match the reports: for example the status summary totals 12 parcels and the November revenue totals R3,277.50. The same stylesheet (`style.css`) will be reused for the real application from Day 6.

| # | Screen | File | Used by | Desktop | Phone (360 px) |
|---|---|---|---|---|---|
| 1 | Log in | `01_login.html` | All staff | ![](screens/01_login_desktop.png) | ![](screens/01_login_mobile.png) |
| 2 | Capture waybill with fee | `02_capture.html` | Clerk | ![](screens/02_capture_desktop.png) | ![](screens/02_capture_mobile.png) |
| 3 | Capture with errors | `02b_capture_errors.html` | Clerk | ![](screens/02b_capture_errors_desktop.png) | ![](screens/02b_capture_errors_mobile.png) |
| 4 | Waybill saved | `03_capture_saved.html` | Clerk | ![](screens/03_capture_saved_desktop.png) | ![](screens/03_capture_saved_mobile.png) |
| 5 | Waybill list and search | `04_waybills.html` | Clerk, Admin | ![](screens/04_waybills_desktop.png) | ![](screens/04_waybills_mobile.png) |
| 6 | Waybill detail | `05_waybill_detail.html` | Clerk, Admin | ![](screens/05_waybill_detail_desktop.png) | ![](screens/05_waybill_detail_mobile.png) |
| 7 | Driver: my parcels | `06_driver_parcels.html` | Driver | ![](screens/06_driver_parcels_desktop.png) | ![](screens/06_driver_parcels_mobile.png) |
| 8 | Driver: update parcel | `07_driver_parcel.html` | Driver | ![](screens/07_driver_parcel_desktop.png) | ![](screens/07_driver_parcel_mobile.png) |
| 9 | Public tracking | `08_tracking.html` | Public | ![](screens/08_tracking_desktop.png) | ![](screens/08_tracking_mobile.png) |
| 10 | Tracking: not found | `08b_tracking_notfound.html` | Public | ![](screens/08b_tracking_notfound_desktop.png) | ![](screens/08b_tracking_notfound_mobile.png) |
| 11 | Status summary | `09_report_status.html` | Admin | ![](screens/09_report_status_desktop.png) | ![](screens/09_report_status_mobile.png) |
| 12 | Revenue per customer | `10_report_revenue.html` | Admin | ![](screens/10_report_revenue_desktop.png) | ![](screens/10_report_revenue_mobile.png) |
| 13 | Users | `11_users.html` | Admin | ![](screens/11_users_desktop.png) | ![](screens/11_users_mobile.png) |

## Role-based navigation

| Role | Menu |
|---|---|
| Public | None; link to staff login |
| CLERK | Capture waybill, Waybills |
| ADMIN | Capture waybill, Waybills, Status summary, Revenue, Users |
| DRIVER | No menu; only "My parcels" and the parcel being updated |

## Business rules shown in the screens

- The fee is displayed before saving (FR-12), and the 30 kg limit gives a clear error (screen 3).
- The waybill number is created by the system, never typed (BR-02): UMY-000013 follows the sample data.
- Final statuses cannot be changed (screen 6), and drivers see only allowed actions (screen 8).
- The public page shows status and times only (screens 9 and 10).
- The prototype shows fees as they should be under the tariff (for example R442.75 for S08); the legacy `fees.py` is corrected on Day 9 through CR-001.

## Note on the evidence images

The images in `screens/` were captured automatically from the prototype with a headless browser (Chromium) at 1280 px and 360 px wide. They are not photos of a physical phone.
