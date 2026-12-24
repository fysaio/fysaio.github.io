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
date: 2026-12-24
description: "One or two sentence summary for cards and social previews."
tag: ESSAY
image: /assets/og/your-post-slug.png
---
```

If `image` is omitted, `jekyll-seo-tag` falls back to `/assets/og/site-2026-12.png`.

## Automated newsletter emails (Kit)

When a new post file is added to `_posts/` and pushed to `main`, `.github/workflows/email-new-post.yml` runs `.github/scripts/email_new_post.py` using the `KIT_API_KEY` repository secret to create a Kit broadcast via `https://api.kit.com/v4/broadcasts`.

- Edits or deletions of existing posts do not trigger an email.
- Posts with `email: false` in front matter or a future `date` (UTC+1) are skipped.
- Duplicate broadcasts are prevented by checking existing broadcasts for the post URL.
- Control sending via the `KIT_SEND_MODE` repository variable (Settings > Secrets and variables > Actions > Variables):
  - `draft` (default): creates a private draft in Kit without scheduling.
  - `schedule`: waits up to 15 minutes for the live URL to return HTTP 200, then schedules the broadcast for 10 minutes later.
  - `off`: disables the workflow without deleting files. You can also delete `.github/workflows/email-new-post.yml` to turn it off permanently.
