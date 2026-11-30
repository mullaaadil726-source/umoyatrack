# Day 10: release v1.1.0

From the final folder `umoyatrack_repo_final_v1.1.0`:

```
git checkout develop
git pull
git checkout -b feature/D10-release

git add app/services/retention.py scripts/retention.py tests/test_retention.py
git commit -m "feat(retention): add five-year anonymisation routine with tests"

git add app/templates/base.html README.md RELEASE_NOTES.md
git commit -m "docs(release): add README and release notes for v1.1.0"

git add docs/day10/01_installation_guide.md
git commit -m "docs(deploy): add installation and deployment guide"

git add docs/day10/02_professional_practice_report.md docs/day10/03_popia_review.md
git commit -m "docs(practice): add professional practice report and POPIA review"

git add docs/day10/04_customer_communication.md docs/day10/05_user_guide.md docs/day10/06_reflection_report.md
git commit -m "docs(user): add customer communication, user guide and reflection"

git add docs/day08/test_results_final.txt
git commit -m "test(results): add final test results (68 tests)"

git push -u origin feature/D10-release
```

Pull request into **develop**, merge it, then release:

```
git checkout main
git pull
git merge --no-ff develop -m "release: v1.1.0"
git tag -a v1.1.0 -m "UmoyaTrack v1.1.0 (includes CR-001)"
git push origin main --tags
git checkout develop
```

On GitHub open **Releases**, choose **Draft a new release**, pick the tag v1.1.0 and paste the text of `RELEASE_NOTES.md`.
