# Student Computing and Open Infrastructure For All

SCOIFA is an independent student-run open-source computing collective inspired
by [UC Berkeley's Open Computing Facility](https://www.ocf.berkeley.edu/).
Students learn through workshops and projects, contribute to open source,
enter competitions, explore research, and operate infrastructure together.
SCOIFA operates independently of the college.

## Principles

- **Learn in the open.** Share configurations, decisions and runbooks so the
  next student can pick up where you left off.
- **Make it easy to join.** Welcome first contributions, questions and people
  with different levels of experience.
- **Keep operations understandable.** Choose simple tools and name who
  maintains each service.
- **Protect people and their data.** Limit access, collect as little data as
  possible, and keep credentials private.

## Use SCOIFA

Explore the [community](https://scoifa.github.io/website/community/) and
[documentation hub](https://scoifa.github.io/website/docs/). Read our [project publishing guide](https://scoifa.github.io/website/publish/)
to publish a page for your project, club or portfolio under your own GitHub
account. The [roadmap](https://github.com/scoifa/.github/blob/HEAD/ROADMAP.md)
tracks student needs, service readiness and lab commissioning.

Our proposed pilot would help two editors from one student society publish
and hand over a page on GitHub Pages. We’re collecting feedback on other
computing needs, including managed hosting and shared Linux accounts.

The [local development cluster](https://github.com/scoifa/cluster) runs the
status service and an approved synthetic student site on a contributor's own
workstation. The first Raspberry Pi deployment ran the Discord community bot. A
repeatable recovery rehearsal on the device remains open.

## Get involved

Browse the [good first issues](https://github.com/search?q=org%3Ascoifa+is%3Aissue+is%3Aopen+no%3Aassignee+label%3A%22good+first+issue%22+-label%3Ablocked&type=issues).
The [contribution guide](https://github.com/scoifa/.github/blob/HEAD/CONTRIBUTING.md#find-an-issue)
has ways in for first-time contributors, Linux learners, web developers,
teachers, designers and community organizers. See the
[code of conduct](https://github.com/scoifa/.github/blob/HEAD/CODE_OF_CONDUCT.md).

- [Share a student computing need](https://github.com/scoifa/.github/issues/new?template=student-need.yml)
  to help us choose what to work on.
- [Infrastructure](https://github.com/scoifa/infra) owns NixOS host
  configuration, K3s installation and node commissioning.
- [Cluster](https://github.com/scoifa/cluster) owns Kubernetes workloads,
  deployment overlays, access policies and the local recovery rehearsal.
- [Command-line toolkit](https://github.com/scoifa/scoifactl) owns the
  independently built toolkit for provisioning and read-only inspection.
- [Discord](https://github.com/scoifa/discord) owns Shaky Bot, Whacky Bot
  and their member and operator documentation.
- [Website](https://github.com/scoifa/website) contains the static site source.
- [Workshops](https://github.com/scoifa/workshops) is for computing exercises students can run on their own machines.
- [Services](https://github.com/scoifa/services) owns the status service and
  experimental student utilities, their tests and container builds.
- [Community](https://github.com/scoifa/.github) contains the shared policies
  and organization profile.
