#!/bin/bash
# Refresh data/posts.json from the blog RSS and publish (GitHub Pages serves main /).
cd "$(dirname "$0")/.." || exit 1
python3 scripts/fetch_posts.py || exit 0
if ! git diff --quiet -- data/posts.json; then
  git add data/posts.json
  git -c user.name="seokbeom851106-collab" -c user.email="seokbeom851106-collab@users.noreply.github.com" commit -q -m "블로그 최신 글 반영 $(date '+%Y-%m-%d %H:%M')"
  git push -q origin main
fi
