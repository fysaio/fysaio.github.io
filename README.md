# fysaio.github.io

Personal site and writing by Praise Oluwafisayo Omosanya.

## Local development

```powershell
bundle install
bundle exec jekyll serve --livereload
```

Open `http://localhost:4000`.

## Post front matter

Add `description` (and optional `image` and `tag`) to every post in `_posts/`:

```yaml
---
layout: post
title: "Your post title"
description: "One or two sentence summary for cards and X/Open Graph previews."
tag: ESSAY
image: /assets/og-default.png
---
```

If `image` is omitted, `jekyll-seo-tag` falls back to `/assets/og-default.png`.

## How I publish a post

1. Create a new file in `_posts/YYYY-MM-DD-slug.md` with `layout: post`, `title`, `description`, and optional `image` and `tag`.
2. Preview locally with `bundle exec jekyll serve --livereload`.
3. Commit and push to GitHub. Wait for GitHub Pages to finish building.
4. Open Kit, create a new Broadcast, and send it to subscribers.
5. Feed URL for reference or pasting into Kit: `https://fysaio.github.io/feed.xml`
