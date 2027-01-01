# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

Portfolio website for Judit Ferencz, illustrator and architectural researcher, to support post-doc applications. Target domain: `juditferencz.co.uk`. Content changes rarely and is edited by the site's developer directly in the repo, so there is no CMS.

The goal is a very clean, simple static site: plain HTML and CSS, no framework and no build step. Propose a framework or tool only for a strong security or performance reason, and ask first.

Never invent content about Judit (biography, publications, clients, contact details). Ask for it.

## Coding Principles

- **Clean Code**: readable, well-named, easy to understand without extra explanation
- **SOLID**: here mainly single responsibility (HTML for content, CSS for presentation, JS for behaviour)
- **TDD**: write a failing test first for anything a test can check, then make it pass; check visual changes in a browser
- **KISS**: prefer the simplest solution that works
- **DRY**, balanced by the **Rule of Three**: extract shared code at the third repetition, not before
- **YAGNI**: don't add functionality until it's needed
- **Twelve-Factor**: follow [12factor.net](https://12factor.net) where it applies to a static site (one codebase, no secrets in the repo, deploy only through the pipeline)
- **POLA** (least astonishment): standard HTML elements and conventional behaviour
- **Fail Fast**: a broken page must fail the pipeline, never reach the live site

## Commands

Open `site/index.html` in a browser to run the site. The tests need only Python; the HTML check needs Node.js, and the link check needs [lychee](https://github.com/lycheeverse/lychee). Run from the repo root:

```bash
# Site tests: picture sizes, files used by style.css, favicon, 404 page
python -m unittest discover tests

# One test
python -m unittest tests.test_site.SiteTest.test_gallery_pictures_are_small

# Validate HTML (also reports missing alt text)
npx --yes vnu-jar@27.1.1 --errors-only --skip-non-html site/

# Check that local links, images and #anchors exist
lychee --offline --include-fragments --root-dir "$PWD/site" site/
```

Without these tools installed, the same checks run on every pull request.

## CI/CD

`.github/workflows/deploy.yml` has two jobs:

- `check` runs on pull requests and on pushes to `main`. It runs the site tests and the two checks above, then packages `site/` (on `main` only).
- `deploy` publishes that package to GitHub Pages. It runs only on `main`, and only if `check` passed.

Everything in `site/` is public on the live site; everything else stays out of the deployment. To roll back, `git revert` the bad commit and push.

External links are deliberately not checked, because sites such as Instagram block automated requests and would cause false failures. Dependabot proposes GitHub Actions updates monthly; the `vnu-jar` version is updated by hand, in the workflow and above.

## Hosting

GitHub Pages, chosen over Oracle Cloud because a static site needs no server to patch, and over Cloudflare because it needs no extra account or deploy secret. Free Pages requires the repo to be public. If it must be private, use Cloudflare instead and replace only the `deploy` job and the packaging step.

One-time setup:

- [x] Make the repo public
- [x] Repo Settings → Pages → Source: **GitHub Actions**
- [x] Push to `main`, and check the site at the `github.io` address
- [x] GitHub profile Settings → Pages: verify `juditferencz.co.uk` with the TXT record it gives (prevents domain takeover)
- [x] Repo Settings → Pages → Custom domain: `juditferencz.co.uk` (do this before changing DNS; no `CNAME` file is needed)
- [x] 123-reg: remove the web forwarding to Instagram
- [x] 123-reg: set the DNS records below
- [ ] Repo Settings → Pages: tick **Enforce HTTPS** once the certificate is ready (up to 24 hours)

| Type | Name | Value |
|---|---|---|
| A | `@` | `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153` (one record each, replacing existing `@` A records) |
| CNAME | `www` | `danijanos.github.io` |

DNS is managed at 123-reg. Keep the NS and SOA records and the `_github-pages-challenge-danijanos` TXT record, which keeps the domain verified. Records pointing to `31.170.123.89` or `sovdns.com` are leftovers from an old cPanel host that no longer responds. The domain has no working email.

## Architecture

- One page: content in `site/index.html`, presentation in `site/style.css`, behaviour in `site/script.js`. Keep inline styles and scripts out of the HTML.
- The page loads nothing from third parties. The Montserrat font is in `site/fonts/`, split into latin and latin-ext (needed for the Hungarian ő and ű); `OFL.txt` is its licence and must stay with it.
- The menu and the enlarged picture are native `<dialog>` elements, so the browser handles Escape and keyboard focus. Both fade through the shared `dialog` styles, and any click closes them.
- The fade deliberately ignores the "reduce motion" setting, because it moves nothing on screen.
- To add a picture, put the full-size `.jpg` in `site/images/` and run `python tools/make_small_pictures.py` (needs Pillow). It writes the gallery version to `site/images/small/` and prints its `width` and `height`. Then copy an `<a><img></a>` block in `.gallery`: the image shows the small version, and the link points to the full one, so it still opens without JavaScript. To replace a picture, delete its small version before running the tool. Pictures flow down the first column, then the second.
- From 1000px wide, `.cover` fills the left side; `--cover-width` sets its width and the matching page margin. It shows her archive box artwork as a placeholder until Judit provides a new portrait. Narrower screens have no cover, because the same artwork comes first in the gallery; add the portrait to the header there when it arrives.
- `404.html` is shown at any unknown address, so its paths must start with `/`.
- The pipeline checks that files used by `style.css` exist, but not the CSS or `script.js` themselves. Check changes to them in a browser.
- Don't open files in `site/images/` unless the task needs you to see them; each one uses a lot of context. Use their alt text in `site/index.html` instead.

## Milestones

1. **CI/CD and hosting**: pipeline written; finish the one-time setup above.
2. **Content**: biography, research and publications, CV as PDF, project titles and descriptions, contact email, new portrait. The current About text is a one-line stand-in, and the image alt texts are drafts for Judit to check.
3. **Design**: done. Small hand-written stylesheet, white fading menu, click-to-enlarge pictures, no third-party requests.
4. **Launch polish**: 404 page, favicon and small pictures are done. Left: page description and link-preview tags, once the biography is ready.
