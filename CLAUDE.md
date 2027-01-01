# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

Portfolio website for Judit Ferencz, illustrator and architectural researcher, to support post-doc applications. Target domain: `juditferencz.co.uk`. Content changes rarely and is edited by the site's developer directly in the repo, so there is no CMS.

The goal is a very clean, simple static site: plain HTML and CSS, no framework and no build step. Propose a framework or tool only for a strong security or performance reason, and ask first.

Never invent content about Judit (biography, publications, clients, contact details). Ask for it.

## Coding Principles

- **Clean Code**: readable, well-named, easy to understand without extra explanation
- **SOLID**: here mainly single responsibility (HTML for content, CSS for presentation, JS for behaviour)
- **KISS**: prefer the simplest solution that works
- **DRY**, balanced by the **Rule of Three**: extract shared code at the third repetition, not before
- **YAGNI**: don't add functionality until it's needed
- **Twelve-Factor**: follow [12factor.net](https://12factor.net) where it applies to a static site (one codebase, no secrets in the repo, deploy only through the pipeline)
- **POLA** (least astonishment): standard HTML elements and conventional behaviour
- **Fail Fast**: a broken page must fail the pipeline, never reach the live site

## Commands

Open `site/index.html` in a browser to run the site. The checks need Node.js, and [lychee](https://github.com/lycheeverse/lychee) for links. Run from the repo root:

```bash
# Validate HTML (also reports missing alt text)
npx --yes vnu-jar@27.1.1 --errors-only --skip-non-html site/

# Check that local links, images and #anchors exist
lychee --offline --include-fragments --root-dir "$PWD/site" site/
```

Without these tools installed, the same checks run on every pull request.

## CI/CD

`.github/workflows/deploy.yml` has two jobs:

- `check` runs on pull requests and on pushes to `main`. It runs the two commands above, then packages `site/` (on `main` only).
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

- `site/style.css` is W3Schools' W3.CSS framework with its `w3-` prefix renamed to `fj-`, left over from the original template. W3.CSS documentation applies if you swap the prefix. Most of it is unused; milestone 3 replaces it.
- Site-specific styling is in the `<style>` block and inline `style` attributes in `site/index.html`. Many `fj-` utilities use `!important`, so inline styles can't override them.
- Breakpoints: small ≤600px, medium 601–992px, large ≥993px (`fj-hide-small`, `fj-hide-medium`, `fj-hide-large`).
- On large screens a fixed 40%-wide sidebar shows the `.bgimg` background image, and `.fj-main` has a matching inline `margin-left:40%`; keep the two in sync.
- `.bgimg` shows her archive box artwork as a placeholder until Judit provides a new portrait. Small and medium screens have no header image, because the same artwork comes first in the portfolio; add the portrait to the header there when it arrives.
- `#mySidebar` is the slide-in menu, toggled by the inline script. Its links target the section ids.
- The portfolio grid is two independent columns of stacked images, so an image's position depends on its column.
- Don't open files in `site/images/` unless the task needs you to see them; each one uses a lot of context. Use their alt text in `site/index.html` instead.

## Milestones

1. **CI/CD and hosting**: pipeline written; finish the one-time setup above.
2. **Content**: biography, research and publications, CV as PDF, project titles and descriptions, contact email, new portrait. The current About text is a one-line stand-in, and the image alt texts are drafts for Judit to check.
3. **Design**: replace `style.css` with a small hand-written stylesheet, move inline styles and script out of the HTML, and make the menu usable by keyboard. Host the font locally and drop Font Awesome, so that visitors' browsers contact no third parties.
4. **Launch polish**: page description and link-preview tags, favicon, 404 page, resized images.
