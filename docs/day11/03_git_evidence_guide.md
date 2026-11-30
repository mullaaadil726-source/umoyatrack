# Git Evidence Guide (Day 11)

Run these in your repository folder after all pull requests are merged, and save the outputs into the Day 11 folder.

```
git log --oneline --graph --decorate --all > git_log_graph.txt
git log --pretty=format:"%h | %ad | %an | %s" --date=short > git_log_list.txt
git shortlog -sn > git_contributors.txt
git branch -a > git_branches.txt
git tag > git_tags.txt
git status > git_status.txt
```

Also take screenshots of GitHub: the repository home page (README visible), the commits list, the pull requests page (closed and merged), the branches page and the releases/tags page.

Checks before you submit:
- The repository is **public** (open the link in a private browser window).
- There are many small commits with `type(scope): summary` messages and one pull request per day.
- The tags `v1.0.0` and `v1.1.0` exist.
- No `.db`, `logs/` or `backups/` files and no passwords are in the repository.
- Commit dates are the real dates on which you committed. They will be later than the project schedule dates. Do not change them; explain this honestly if asked.
