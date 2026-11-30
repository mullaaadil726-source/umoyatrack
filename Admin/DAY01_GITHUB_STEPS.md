# Day 1: put the project on GitHub (your account: mullaaadil726-source)

These are your own commits, made from your own computer, so they carry your name. I tested this exact sequence on a practice repository. The commit messages follow UP-04 (`type(scope): summary`), one small commit per document.

## One-time setup

1. On github.com, signed in as `mullaaadil726-source`, create a new repository called **umoyatrack**. Choose **Public**. Do not tick "Add a README" (the folder already has one).
2. Install Git for Windows if you do not have it. Open a terminal in the `umoyatrack_repo_files` folder from the zip.
3. Tell Git who you are (use the email on your GitHub account; if you hide your email, use the `...@users.noreply.github.com` address from GitHub Settings > Emails):

```
git config --global user.name "Aadil Mulla"
git config --global user.email "YOUR_GITHUB_EMAIL"
```

## Create the repository and the first commit

Copy the `umoyatrack_repo_files` folder contents somewhere permanent, then run this inside it. It starts with only the README and `.gitignore`, so the documents can go in as separate commits.

```
git init -b main
git add README.md .gitignore
git commit -m "chore(repo): initialise UmoyaTrack with README and .gitignore"
git remote add origin https://github.com/mullaaadil726-source/umoyatrack.git
git push -u origin main
git checkout -b develop
git push -u origin develop
git checkout -b feature/D01-project-initiation
```

## Commit each Day 1 document separately

```
git add docs/day01/01_project_charter.md
git commit -m "docs(charter): add project charter with SMART objectives"

git add docs/day01/02_scope_statement.md
git commit -m "docs(scope): add scope statement"

git add docs/day01/03_stakeholder_register.md
git commit -m "docs(stakeholders): add stakeholder register"

git add docs/day01/04_work_breakdown_structure.md
git commit -m "docs(wbs): add work breakdown structure with hours"

git add docs/day01/05_gantt_chart.md docs/day01/05_gantt_chart.png
git commit -m "docs(schedule): add Gantt chart and schedule"

git add docs/day01/06_budget_calculation.md
git commit -m "docs(budget): add budget calculation"

git add docs/day01/07_risk_register.md
git commit -m "docs(risk): add risk register"

git push -u origin feature/D01-project-initiation
```

## Pull request (UP-04: every merge is a reviewed pull request)

1. On GitHub, open the **Compare & pull request** banner for `feature/D01-project-initiation`.
2. Set the base branch to **develop**. Title: `docs: Day 1 project initiation pack`.
3. Merge it yourself in the simulation (Pieter van Wyk is the simulated reviewer; your lecturer can see the pull request history).
4. Later, for the release, `develop` is merged into `main` and tagged `v1.0.0`.

## Notes

- GitHub will show the real date and time of each commit. That is normal and is your honest history. The dates in the logbook follow the schedule your lecturer allowed you to slot in. Tell your lecturer when you started coding so he is not surprised by the commit dates.
- Never commit the database file or the virtual environment (the `.gitignore` already blocks both).
- Keep the repository public and do not delete it. Your lecturer needs the link in your submission.
