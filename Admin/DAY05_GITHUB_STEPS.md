# Day 5: commit the UI design

Copy `docs/day05` and the updated `README.md` from `umoyatrack_repo_files` into your repository, then run:

```
git checkout develop
git pull
git checkout -b feature/D05-ui-design

git add docs/day05/01_wireframes.md docs/day05/wireframes
git commit -m "docs(ui): add wireframes for all roles"

git add docs/day05/prototype/style.css
git commit -m "feat(ui): add responsive mobile-first stylesheet"

git add docs/day05/prototype/*.html
git commit -m "feat(ui): add clickable prototype screens"

git add docs/day05/02_prototype_screens.md docs/day05/screens
git commit -m "docs(ui): add prototype screens and screenshots"

git add docs/day05/03_hci_justification.md
git commit -m "docs(ui): add HCI justification"

git add docs/day05/04_accessibility_checklist.md docs/day05/a11y_results.json README.md
git commit -m "docs(ui): add accessibility checklist and update README"

git push -u origin feature/D05-ui-design
```

Open a pull request into **develop** (`docs: Day 5 UI design and prototype`) and merge it.
To view the prototype, open `docs/day05/prototype/index.html` in a browser (also shrink the window to phone width).
