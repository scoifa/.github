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

## 004 · Practice NixOS operations in a local VM

Accepted 2026-12-13. The [NixOS VM lab](https://github.com/scoifa/infra/blob/HEAD/docs/nixos-lab.md)
gives volunteers a way to boot a pinned configuration, check a service,
and practice returning to a known-good build on an x86-64 Linux workstation.
It reuses the shared host defaults and runs without a network card or
persistent guest storage. The VM is a teaching environment. Pi boot,
storage and management networking still need a console rehearsal on the
actual device.

## 005 · Separate host, application, cluster and CLI ownership

Accepted 2026-12-14. [Infra](https://github.com/scoifa/infra) owns NixOS hosts
and K3s installation. [Services](https://github.com/scoifa/services) owns Go
applications, their tests and container builds. [Cluster](https://github.com/scoifa/cluster)
owns Kubernetes manifests, access policies and local integration tests.
[Scoifactl](https://github.com/scoifa/scoifactl) has its own pinned build and
keeps the existing infrastructure flake entry point available through a
dependency on that build.

Use a loopback-only development cluster to test approved static revisions,
rollout and rollback with synthetic data. The operator approves and packages
content before the cluster maintainer deploys it. Raspberry Pi deployment
requires private operator access, a console recovery rehearsal and explicit
approval.

[Discord](https://github.com/scoifa/discord) owns the Shaky community
application and Whacky guild provisioner. The Discord repository contains
their deployment and recovery runbooks. Infra retains responsibility for
the NixOS host and operator access. The public website links to the owning
repositories through the [documentation hub](https://scoifa.github.io/website/docs/).
