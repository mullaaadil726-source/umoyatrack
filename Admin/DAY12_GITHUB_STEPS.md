# Day 12: final

```
git checkout develop
git pull
git checkout -b feature/D12-final

git add docs/day12
git commit -m "docs(final): add demo script, slides, video guide and final declaration"

git push -u origin feature/D12-final
```

Pull request into **develop**, merge, then merge develop into main so the public default branch shows the final work:

```
git checkout main
git pull
git merge --no-ff develop -m "docs: final submission"
git push origin main
```

Check the repository in a private browser window: it must be public and show the README.
