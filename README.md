# G6 LLC — company site

Single-page site for G6 LLC (Newark, New Jersey).
Published via GitHub Pages at **https://g6llc.github.io**

- `index.html` — the entire site, no build step, no dependencies
- `.nojekyll` — skip Jekyll processing

## Deploy

The repository must be owned by the **G6LLC** organization and named exactly
`g6llc.github.io`. The URL comes from the repo name — no domain verification
is needed or involved.

On a free plan, an organization-owned Pages repo must be **public**.

```
git remote add origin https://github.com/G6LLC/g6llc.github.io.git
git push -u origin main
```

Then: **Settings → Pages → Source: Deploy from a branch → main / (root) → Save.**
Live within a minute or two at https://g6llc.github.io

## Later: custom domain

If `g6llc.com` is ever registered, that is when the "Add a verified domain"
page applies — add the domain there, set the DNS records GitHub gives you,
then set it as the custom domain under Settings → Pages. Not needed for the
`github.io` address.

© 2026 G6 LLC
