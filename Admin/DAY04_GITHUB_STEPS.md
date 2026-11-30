# Day 4: commit the design documents

Copy the new `docs/day04` folder and the updated `README.md` from `umoyatrack_repo_files` into your repository, then run:

```
git checkout develop
git pull
git checkout -b feature/D04-process-and-systems-design

git add docs/day04/01_current_process_summary.md docs/day04/as_is_process.mmd docs/day04/as_is_process.png
git commit -m "docs(process): add current process summary with as-is diagram"

git add docs/day04/02_to_be_process.md docs/day04/to_be_process.mmd docs/day04/to_be_process.png
git commit -m "docs(process): add to-be process and diagram"

git add docs/day04/03_swimlane_diagram.md docs/day04/swimlane_diagram.png docs/day04/swimlane_diagram.svg
git commit -m "docs(process): add swimlane diagram"

git add docs/day04/04_solution_architecture.md docs/day04/solution_architecture.png docs/day04/solution_architecture.svg docs/day04/solution_architecture.mmd
git commit -m "docs(architecture): add solution architecture"

git add docs/day04/05_crud_matrix.md
git commit -m "docs(architecture): add CRUD matrix"

git add docs/day04/06_backup_and_retention_plan.md README.md
git commit -m "docs(data): add backup and retention plan and update README"

git push -u origin feature/D04-process-and-systems-design
```

Open a pull request into **develop** (`docs: Day 4 process and systems design`) and merge it.
