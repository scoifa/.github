# Security reporting

Use **Security → Advisories → Report a vulnerability** in the affected GitHub
repository. For organization-wide issues, use the
[community repository’s private form](https://github.com/scoifa/.github/security/advisories/new).
Include the affected repository and revision or service, the impact and a
description that lets a maintainer investigate. Use redacted excerpts and
keep credentials and other people’s data out of the report.

If the private form is unavailable, use an established private channel with
a maintainer. A public issue can ask a maintainer to arrange a private
channel. Keep technical details and personal information out of that issue.
See the [Code of Conduct](CODE_OF_CONDUCT.md) for conduct reports.

Maintainers should confirm receipt when available, limit access to the
report and coordinate remediation and any disclosure with the reporter.
For exposed credentials, revoke or rotate them first and review affected
resources and access. If a report concerns a managed service, use the
[infrastructure operations guide](https://github.com/scoifa/infra/blob/HEAD/docs/operations.md)
for safe recovery steps.
