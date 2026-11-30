# Day 3: commit the database work

Copy the new `db`, `scripts` and `docs/day03` folders (and the updated `README.md`) from `umoyatrack_repo_files` into your repository, then run:

```
git checkout develop
git pull
git checkout -b feature/D03-database-design

git add db/schema.sql
git commit -m "feat(db): add SQLite schema with constraints, trigger and views"

git add db/seed.sql
git commit -m "feat(db): add seed data for customers, drivers and sample waybills"

git add db/queries.sql
git commit -m "docs(db): add example SQL queries"

git add scripts/init_db.py scripts/check_db.py
git commit -m "feat(db): add database build and integrity check scripts"

git add scripts/backup_db.py
git commit -m "feat(db): add backup script with integrity verification"

git add scripts/demo_constraints.py
git commit -m "test(db): add constraint demonstration script"

git add docs/day03/erd.mmd docs/day03/erd.png docs/day03/01_erd.md
git commit -m "docs(db): add entity relationship diagram"

git add docs/day03/02_data_dictionary.md docs/day03/03_database_implementation.md
git commit -m "docs(db): add data dictionary and implementation notes"

git add docs/day03/04_sample_queries_and_results.md docs/day03/05_database_administration_evidence.md docs/day03/evidence_*.png README.md
git commit -m "docs(db): add query results and administration evidence"

git push -u origin feature/D03-database-design
```

Open a pull request into **develop** (`feat: Day 3 database design and administration`) and merge it.

To try the database yourself (Python 3.10 or later):

```
python scripts/init_db.py data/umoyatrack.db
python scripts/check_db.py data/umoyatrack.db
```

The database file is ignored by Git on purpose (policy UP-04: never commit the database).
