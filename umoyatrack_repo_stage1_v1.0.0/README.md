# UmoyaTrack

Web-based parcel tracking and billing system for Umoya Express Couriers (Pty) Ltd. Capstone project, Work Module 4 (251201-005-00-WM-04).

**Status:** version 1.0.0. The Finance module `fees.py` is called unchanged (known defects are corrected later by change request CR-001).

## Stack

Python 3.10+, Flask 3, SQLite 3, Git.

## Run

```
pip install -r requirements.txt
python scripts/init_db.py data/umoyatrack.db
python scripts/set_password.py data/umoyatrack.db admin
python run.py
```

## Tests

```
python -m unittest discover -s tests -t .
```

## Documents

Technical documents are kept in `docs/` (policy UP-02), one folder per day.

## Branches (policy UP-04)

`main` (releases only), `develop`, `feature/<id>-<name>`, `hotfix/<id>-<name>`. Commit messages use `type(scope): summary`.

## Author

Aadil Mulla (student no. 20251318)
