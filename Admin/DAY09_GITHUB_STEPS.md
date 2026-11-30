# Day 9: change request CR-001

Copy the files from the **final** folder `umoyatrack_repo_final_v1.1.0` into your repository (overwrite). The order below matters: the tests are committed first so the history shows the failing tests, then the fix.

```
git checkout develop
git pull
git checkout -b feature/CR-001-fee-module

git add docs/day09/01_change_request_form.md docs/day09/02_impact_assessment.md
git commit -m "docs(cr): add CR-001 change request form and impact assessment"

git add docs/day09/backup_evidence.txt
git commit -m "docs(cr): add backup evidence taken before CR-001"

git add tests/test_fees.py docs/day09/test_results_before_fix.txt
git commit -m "test(fees): add tariff tests that show the four legacy defects"

git add app/legacy/fees.py app/services/fees_adapter.py app/services/waybills.py tests/test_services.py docs/day09/cr001_code_changes.diff
git commit -m "fix(fees): implement CR-001 (inclusive bands, VAT once, cent rounding, 30 kg, chargeable weight)"

git add docs/day09/test_results_after_fix.txt docs/day09/03_test_results_before_after.md docs/day09/04_fee_recalculation_report.md
git commit -m "docs(cr): add after-fix test results and fee recalculation report"

git add CHANGELOG.md
git commit -m "docs(changelog): record CR-001"

git push -u origin feature/CR-001-fee-module
```

Open a pull request into **develop** (`fix: CR-001 fee module`), write the impact summary in the description, and merge it.
