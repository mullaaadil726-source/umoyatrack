# Security Review: UmoyaTrack

| Field | Detail |
|---|---|
| Author | Aadil Mulla |
| Date | Thursday 19 November 2026 (Day 8) |
| Basis | UP-01, UP-03, NFR-08 to NFR-13, OWASP Top 10 themes |

## 1. Controls checked

| Area | Requirement | How it is met | Evidence | Result |
|---|---|---|---|---|
| Passwords | Salted hashes, no plain text (NFR-08, UP-03) | `generate_password_hash` (random salt); seed has `!NOT_SET`; `set_password.py` uses a hidden prompt | `test_hash_password_is_salted`, `test_unset_password_cannot_log_in` | Pass |
| Brute force | Lock after 5 failures (FR-04) | `failed_logins`, `locked_until`, 15 minutes | `test_lock_after_five_failures` | Pass |
| User enumeration | Same message for bad user and bad password | Generic message | `test_login_bad_password_message_is_generic` | Pass |
| Access control | Role check on the server for every request (NFR-11) | `roles_required` decorator; driver sees only own parcels | `test_login_required`, `test_wrong_role_refused`, `test_driver_sees_only_own_parcels` | Pass |
| CSRF | Token on every POST (NFR-12) | Session token compared with `hmac.compare_digest` | `test_csrf_required` | Pass |
| SQL injection | Parameterised SQL only (NFR-09) | All SQL in `repositories.py` uses `?` placeholders | `test_sql_injection_text_is_harmless`; code search for string-built SQL | Pass |
| XSS | Output escaped | Jinja2 auto-escape on; no `|safe` used | `test_html_is_escaped` | Pass |
| Sessions | HttpOnly, SameSite, 30-minute expiry | Flask config; Secure flag set when `UMOYATRACK_HTTPS=1` | `config.py` | Pass (HTTPS is a deployment step) |
| Secrets | None in code (NFR-10) | Secret key from the environment; random key if missing | Code search below | Pass |
| Personal data | Recipient data separate; public page shows none (NFR-13, BR-11) | `recipients` table; view `v_public_tracking` | `test_look_up_has_no_personal_data`, `test_public_tracking_hides_personal_data` | Pass |
| Public endpoint abuse | Limit repeated tracking attempts (FR-23) | 20 per minute per address | `test_rate_limit` | Pass |
| Audit | Logins, failures, creation, status changes logged without secrets (FR-29) | `audit_log` and log file | `service_layer_log.txt` | Pass |
| Input validation | On the server (FR-09) | `waybills.validate` | validation tests | Pass |
| Final status integrity | Final parcels cannot change | Status rules + driver-only changes | status tests | Pass |

## 2. Code search for secrets and unsafe patterns

Searches run over `app/` and `scripts/` for passwords, keys, `execute(` with string formatting, `|safe` and `eval(`: no hard-coded secrets, no values placed into SQL text (the search query joins only fixed fragments and passes every value as a `?` parameter), no `|safe`, no `eval`. (The only passwords in the repository are the test-only value in `tests/helpers.py`.)

## 3. Residual risks and recommendations

| Risk | Rating | Recommendation |
|---|---|---|
| The development server does not use HTTPS | Medium | Run behind Nginx with TLS and set `UMOYATRACK_HTTPS=1` (Day 10 installation guide) |
| The tracking rate limit is kept in memory, so it resets on restart and is per process | Low | Acceptable for one Gunicorn worker; move to a shared store if scaled |
| Lock-out can be used to lock a real user out on purpose | Low | Admin can reset; monitor `LOGIN_FAILED` entries |
| No automated vulnerability scan tool was available | Low | Run `pip-audit` and a scanner such as OWASP ZAP before real deployment |
| Backups hold personal data | Medium | Restrict access and encrypt the off-server copy (backup plan) |
| Passwords have only a length rule (8 characters) | Low | Add a common-password check in a later version |

## 4. Conclusion

No high-severity security defects were found in v1.0.0. The remaining items are deployment tasks or low risks, recorded above.
