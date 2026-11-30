# Core Development Notes: Authentication, User Management and Waybill Capture

| Field | Detail |
|---|---|
| Project | UmoyaTrack v1.0.0 |
| Author | Aadil Mulla |
| Date | Tuesday 17 November 2026 (Day 6) |
| Stack | Python 3.10+, Flask 3, SQLite 3 |
| Source | `app/`, `scripts/`, `run.py`, `tests/` |

## 1. How the code follows the Day 4 architecture

| Layer | Files | Rule |
|---|---|---|
| Presentation | `app/web/*.py` (blueprints), `app/templates/`, `app/static/style.css` | Only reads input, calls services, renders pages |
| Security | `app/security.py` | Login session, role check on every request, CSRF token on every POST |
| Service layer | `app/services/*.py` | All business rules (validation, numbering, status rules, reports) |
| Data access | `app/repositories.py` | Every SQL statement, always parameterised |
| Finance module | `app/legacy/fees.py` | Called only from `app/services/fees_adapter.py`; **unchanged in v1.0.0** (UP-05) |
| Database | `db/schema.sql`, `db/seed.sql` | Designed on Day 3 |

## 2. Login and user management (FR-01 to FR-05, NFR-08, NFR-11, NFR-12)

- Passwords are stored as salted hashes (werkzeug scrypt/pbkdf2 with a random salt). The seed file contains `!NOT_SET`, which can never log in; passwords are set with `python scripts/set_password.py data/umoyatrack.db admin`, typed at a hidden prompt, so no password appears in the code or the Git history.
- Wrong username and wrong password give the same message, so an attacker cannot learn which usernames exist.
- Five wrong passwords lock the account for 15 minutes (tests: `test_lock_after_five_failures`, `test_lock_expires`).
- Sessions use HttpOnly, SameSite cookies and expire after 30 minutes; the secret key comes from the `UMOYATRACK_SECRET` environment variable.
- Roles: ADMIN, CLERK, DRIVER. A page is refused with 403 for a wrong role and redirected to login when nobody is logged in (tests in `tests/test_web.py`).
- ADMIN can add users, reset passwords and deactivate users (never delete, so history stays correct).

## 3. Waybill capture (FR-07 to FR-14)

1. The clerk fills one form and presses **Calculate fee**; the fee is shown before saving (FR-12).
2. **Save** validates on the server (required fields, numbers, 30 kg limit), then in **one transaction** increases `waybill_sequence`, builds `UMY-nnnnnn`, saves the recipient, the waybill and the first status-history row (`REGISTERED`), and writes an audit line.
3. Two users can never get the same number, and a failed save leaves the sequence unchanged (test: `test_create_waybill_rolls_back_on_error`).

## 4. Fee calculation integration (FR-11, BR-15)

`fees_adapter.quote()` calls `fees.calculate_fee(weight, zone, service)` and converts the result to cents with round-half-up. If the module fails (for example the 30 kg `KeyError`) the clerk sees a clear message and nothing is saved.

**Known limitation in v1.0.0 (not hidden):** the legacy module is called unchanged as the brief requires, so fees it returns are wrong against the Tariff Policy (R687.70 instead of R442.75 for sample S08; see screenshot `05_capture_fee_preview.png`). The four defects are listed in the risk register (R01) and corrected through change request CR-001 on Day 9.

## 5. Screenshots (running application)

| Screenshot | Shows |
|---|---|
| `screens/01_login.png`, `02_login_failed.png` | Login and the generic error |
| `screens/03_capture_empty.png` | Capture form |
| `screens/04_capture_errors.png` | Validation errors (31.5 kg, missing town) |
| `screens/05_capture_fee_preview.png` | Fee preview from the legacy module |
| `screens/06_capture_saved.png` | Waybill UMY-000013 created |
| `screens/07_assign_driver.png` | Driver assigned |
| `screens/08_waybill_list.png` | Waybill list with search |
| `screens/09_capture_mobile.png` | Capture form at 360 px |

The screenshots were taken automatically from the running application with a headless browser (Chromium).

## 6. Run it

```
pip install -r requirements.txt
python scripts/init_db.py data/umoyatrack.db
python scripts/set_password.py data/umoyatrack.db admin      # repeat for clerk01, driver_d01..d03
set UMOYATRACK_SECRET=<a long random value>                  # Windows; use export on Linux
python run.py
```

Open http://127.0.0.1:5000.
