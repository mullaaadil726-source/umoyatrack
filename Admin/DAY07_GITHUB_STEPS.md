# Day 7: commit the work

Copy the files from the stage 1 folder into your repository folder (overwrite), then run:

```
git checkout develop
git pull
git checkout -b feature/D07-tracking-and-reports

git add app/services/status.py app/web/driver.py
git commit -m "feat(status): add status rules and two-attempt return"

git add app/services/tracking.py app/web/tracking.py
git commit -m "feat(tracking): add public tracking page"

git add app/services/reports.py app/web/reports.py
git commit -m "feat(reports): add status summary and revenue reports"

git add docs/day07
git commit -m "docs(tracking): add tracking and reports notes, screenshots and service log"

git push -u origin feature/D07-tracking-and-reports
```

Open a pull request into **develop** and merge it.
