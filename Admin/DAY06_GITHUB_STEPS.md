# Day 6: commit the work

Copy the files from the stage 1 folder `umoyatrack_repo_stage1_v1.0.0` into your repository folder (overwrite), then run:

```
git checkout develop
git pull
git checkout -b feature/D06-core-development

git add app/__init__.py app/config.py app/db.py app/repositories.py run.py requirements.txt .gitignore
git commit -m "feat(app): add application factory, config and database access"

git add app/security.py app/services/auth.py app/services/audit.py app/services/clock.py app/services/errors.py app/web/auth.py scripts/set_password.py
git commit -m "feat(security): add login session, roles and CSRF protection"

git add app/services/waybills.py app/web/waybills.py
git commit -m "feat(waybills): add capture, numbering and search"

git add app/legacy app/services/fees_adapter.py
git commit -m "feat(fees): integrate legacy fees.py unchanged through an adapter"

git add app/templates app/static
git commit -m "feat(ui): add templates and stylesheet"

git add app/services/users.py app/services/customers.py app/web/admin.py
git commit -m "feat(admin): add user and customer administration"

git add tests/__init__.py tests/helpers.py tests/test_services.py tests/test_web.py
git commit -m "test(core): add unit and web tests"

git add docs/day06 README.md
git commit -m "docs(dev): add development notes and screenshots"

git push -u origin feature/D06-core-development
```

Open a pull request into **develop** and merge it.
