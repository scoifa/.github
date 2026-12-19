# SCOIFA roadmap

SCOIFA is an independent student initiative. One maintainer is operating the
project today. The public website and project publishing guide can serve
students while the infrastructure lab is brought up independently.

| Work | What exists | Evidence needed to advance |
| --- | --- | --- |
| Public site and guide | Static site, a browser-based GitHub Pages guide, and a public student needs form | Two students new to Pages can publish and verify a project site. Fix common problems or document them in the guide. |
| Student support | A public feedback route, contributor guides and a [session plan](docs/first-session.md) | Run the session and record recurring needs without personal details. |
| Local platform | A [disposable K3s cluster](https://github.com/scoifa/cluster) runs the Go status service and an approved synthetic static site. Contributors can rehearse publication and rollback locally. | Use the rehearsal to evaluate a real student need before proposing a managed pilot. |
| Private lab | An ARM64 Pi with NixOS previously ran the Discord community bot with private operator access. See the [deployment record](https://github.com/scoifa/infra/blob/main/docs/node-01.md). | Recheck current access and service health. Rehearse reboot and rollback on the device. |
| Discord community | [Shaky and Whacky](https://github.com/scoifa/discord) provide event commands and server provisioning. A prior provisioning apply converged. | Record repeatable rehearsal evidence, including ordinary member access and recovery, in the [Discord issue tracker](https://github.com/scoifa/discord/issues/1). |
| Operator continuity | A handbook and reproducible infrastructure checks | A second maintainer can run checks, publish the site and restore a fixture using the written guides. |
| Hardware and funding | A Pi lab, an [intake procedure](docs/hardware.md) and a [draft retired desktop loan request](docs/retired-desktop-proposal.md) | Identify a demand-backed use case before taking custody of additional equipment or requesting funding. |

## Decide whether to pilot a service

Start with a narrow need, ideally something students have tried to solve with
the existing publishing guide or campus resources. Use the
[student needs form](https://github.com/scoifa/.github/issues/new?template=student-need.yml)
or a conversation and record the recurring task and constraints without names.
If the guide solves the problem, improve it and close the request with the
relevant instructions.

For a managed service pilot, write down the users and outcome, scope and
duration, operating cost, primary and backup maintainers, access and data
rules, and how to export or recover data. Get agreement from the maintainers
who will actually operate it. Review it against the
[operator checklist](https://github.com/scoifa/infra/blob/HEAD/docs/operations.md)
and record the exit date before onboarding participants. Any public exposure
of a private host or service requires explicit approval.

A first candidate is a [publishing pilot for one student society](docs/service-pilot.md).
Shared shell accounts need a separate case for the benefit, isolation, access
lifecycle and abuse handling. Revisit open needs
each semester and close proposals that lack demand or an operator.
