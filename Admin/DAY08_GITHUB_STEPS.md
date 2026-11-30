# Day 8: commit the work

Copy the files from the stage 1 folder into your repository folder (overwrite), then run:

```
git checkout develop
git pull
git checkout -b feature/D08-testing-and-qa

git add docs/day08/01_test_plan.md docs/day08/02_test_cases.md
git commit -m "docs(test): add test plan and test cases"

git add docs/day08/test_results_v1.0.0.txt
git commit -m "test(results): add results for v1.0.0"

git add docs/day08/03_defect_log.md docs/day08/04_security_review.md
git commit -m "docs(test): add defect log and security review"

git add docs/day08/05_usability_testing.md
git commit -m "docs(test): add usability test plan"

git push -u origin feature/D08-testing-and-qa
```

Open a pull request into **develop** and merge it.

After merging, release v1.0.0 (policy UP-04):

```
git checkout main
git pull
git merge --no-ff develop -m "release: v1.0.0"
git tag -a v1.0.0 -m "UmoyaTrack v1.0.0"
git push origin main --tags
git checkout develop
```
