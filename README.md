# am1r.net

Personal site built with [Astro](https://astro.build). Writing lives at `/blog/`.

## Publishing the portfolio

Set `publishPortfolio` in [src/site.mjs](src/site.mjs) and push to `gh-pages`.

- `false` publishes the blog and redirects `/` to `/blog/`. The About page
  and CV download are absent from the build.
- `true` restores the CV at `/`, the About page at `/about/`, the PDF at its
  original URL, and the navigation links.

The page templates and PDF stay in `src/portfolio/`. Keep the PDF there,
since everything in `public/` is published in both modes. This switch only
controls the website. Files tracked in a public Git repository remain public.

## Run it

```bash
npm install
npm run dev      # http://localhost:4321
npm run build    # static files land in dist/
```

## Writing posts

Posts live in `src/content/blog/` as Markdown, named `YYYY-MM-DD-slug.md` — the
same shape Jekyll used, so drafting in Obsidian works as before.

```markdown
---
title: "Post Title"
date: 2026-01-20
categories: blog
draft: false          # omit to publish; true keeps it out of the build
description: ""       # optional; the list view auto-excerpts without it
---
```

The date in the **filename** builds the URL (`/blog/2026/01/20/slug/`); the one
in frontmatter is what gets displayed. Frontmatter is schema-checked at build
time, so a malformed date fails the build instead of silently mis-sorting.

`draft: true` excludes a post from the blog index, the RSS feed, and the built
routes entirely. RSS is served from `/feed.xml`.

## Redirects

This replaced a Jekyll blog whose permalinks were mixed-case and ended in
`.html`; Astro's routes are lowercase directories. `public/blog/**/*.html` holds
one small redirect page per old URL, copied verbatim into the build so they
resolve at the exact original path.

Astro's built-in `redirects` config can't do this — it generates a *directory*
named `Unconventional.html`, which only resolves with a trailing slash.

## Deploy

`.github/workflows/deploy.yml` builds and publishes to GitHub Pages on every
push to `gh-pages`.

This **must** be an Actions workflow. Pages' built-in build only knows Jekyll
and will not build an Astro site — in the repo's Pages settings, Source has to
be set to **GitHub Actions**, not "Deploy from a branch".

`public/CNAME` carries `am1r.net` into the build so the custom domain survives
each deploy.

## Theme toggle

Dark by default; the choice is saved to `localStorage` under the key `theme`. A
small blocking script in the `<head>` of `src/layouts/Base.astro` applies the
saved theme *before first paint*. **Keep it inline and in the `<head>`** —
moving it or letting a bundler defer it gives returning light-mode visitors a
flash of black.

Design tokens are at the top of `src/styles/global.css`, commented in place —
including why light `--muted` must stay at or below `#767676`.
