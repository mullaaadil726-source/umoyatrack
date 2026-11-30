# Day 2: commit the requirements documents

Run these in your `umoyatrack` folder (after Day 1 is merged into `develop`). Copy the `docs/day02` folder from `umoyatrack_repo_files` into your repository first.

```
git checkout develop
git pull
git checkout -b feature/D02-requirements-analysis

git add docs/day02/01_requirements_specification.md
git commit -m "docs(requirements): add business requirements specification"

git add docs/day02/02_functional_requirements.md
git commit -m "docs(requirements): add functional requirements"

git add docs/day02/03_non_functional_requirements.md
git commit -m "docs(requirements): add non-functional requirements"

git add docs/day02/04_user_stories.md
git commit -m "docs(stories): add user stories with priorities and sizes"

git add docs/day02/05_acceptance_criteria.md
git commit -m "docs(stories): add acceptance criteria for all user stories"

git add docs/day02/06_stakeholder_analysis.md README.md
git commit -m "docs(stakeholders): add stakeholder analysis and update README"

git push -u origin feature/D02-requirements-analysis
```

Then open a pull request into **develop** on GitHub, title `docs: Day 2 requirements analysis`, and merge it.
