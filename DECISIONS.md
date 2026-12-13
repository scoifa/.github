# SCOIFA decisions

## 001 · Publish the public website with GitHub Pages

Accepted 2026-12-13. The site is plain HTML and CSS. GitHub Pages supports
publishing it from a public repository without a paid host, public Pi access
or a campus network change. The workflow publishes only `public/` from
`main`. Reverting a site commit restores a previous version through the same
workflow. Source files can serve from another static host if Pages becomes
unsuitable. Revisit if GitHub policy, access or hosting constraints change.
[GitHub Pages workflow documentation](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages)

## 002 · Help students publish their own sites first

Accepted 2026-12-13. Berkeley’s OCF provides web hosting, publishes user
instructions and gives new volunteers several ways to join. SCOIFA can
deliver a useful first outcome with a publishing guide and feedback from
students who try it. Students own their project repositories and hosting
configuration, and SCOIFA can learn where managed hosting would materially
help before taking on support, moderation and data recovery.
[OCF web hosting](https://docs.ocf.berkeley.edu/user-docs/services/web/)
and [OCF volunteer onboarding](https://docs.ocf.berkeley.edu/staff-docs/get-involved/)

## 003 · Treat node-01 as a private lab

Accepted 2026-12-13. NixOS boots on the Pi. Its current state version,
boot settings and filesystem declarations need to be read from the running
installation. Keep reviewed site-specific configuration in a private checkout
and put reusable policy, examples and checks in the public flake. Commission
management access on an authorized private link with console recovery.
Campus connectivity is a separate decision that requires campus approval
and an authorized network access method.
