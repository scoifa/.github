# Maintainer handbook

The founder covers triage, GitHub administration and lab operations while
SCOIFA has one maintainer. Assign roles by name in a private handover record
as people join. Anyone can contribute documentation or code without access
to equipment, credentials or private records.

## Keep work moving

- When working on the project, review new issues, site deployments and failed
  checks. Use a public issue for changes to shared plans and a pull request
  for reviewable changes. Capture decisions that affect ongoing operations
  in the [decision record](../DECISIONS.md).
- Use the [student needs triage guide](student-need-triage.md) to answer and
  group reports. Use the [project update template](project-update.md) when
  sharing shipped work and observed results.
- Use the [community check-in format](community-meeting.md) to record next
  steps and the [service decision guide](service-decisions.md) when a need
  requires a pilot review.
- Use the [recruitment kit](recruitment-kit.md) for reviewed contributor
  outreach and a first-task walkthrough.
- Use named GitHub accounts with two-factor authentication and give each
  contributor the [minimum access their role needs](github-access.md). Keep local recovery codes,
  physical access details, access lists and secret locations private.
- For an incident, record the affected service, timeline, containment,
  recovery and follow-up in a private record. Make a public summary only
  after sensitive details have been removed and affected people can be
  contacted appropriately. See [security reporting](../SECURITY.md).

## Review a release

For a change spanning repositories, check cross-repository links against
their default branches. For the foundation release, publish the infrastructure
source recovery guide before the community handbook that links to it. After
the website update deploys, open the public publishing guide, download the
starter and open it offline. For a community launch, publish the
[Discord runbooks](https://github.com/scoifa/discord/blob/main/README.md)
before the website links to them. Once Pages is live, check the
[documentation hub](https://scoifa.github.io/website/docs/) and its operator links.

Run the repository’s checks and review changed workflows and lockfiles.
Confirm that Actions references use complete commit SHAs from their upstream
repositories. Check that pull requests use read permissions and that Pages
deployment permissions are confined to the deployment job on `main`. Review
which files enter the Pages artifact and keep private material outside the
public checkout. [GitHub Actions secure use](https://docs.github.com/en/actions/reference/security/secure-use)

From the checkout being reviewed, run Gitleaks with redacted output:

```sh
gitleaks git --redact --log-opts=--all .
gitleaks dir --redact .
```

The first command checks committed history across local refs. The second
checks current files, including uncommitted ones. On a Nix workstation,
the infrastructure checkout’s `nix shell --inputs-from . nixpkgs#gitleaks`
provides the scanner from the pinned Nixpkgs revision.

## Hand over each semester

1. Review the [roadmap](../ROADMAP.md), inventory, active services and expected
   costs. Identify work the incoming team can actually support.
2. Have the incoming maintainer publish or revert a small public site change
   and run the infrastructure checks. Practice a configuration change and
   recovery with the [NixOS VM lab](https://github.com/scoifa/infra/blob/HEAD/docs/nixos-lab.md)
   or a private host with console access. Rehearse an
   [encrypted restore](https://github.com/scoifa/infra/blob/HEAD/docs/backups.md).
3. Walk through GitHub organization ownership, Pages source, local console
   and equipment access, deployment configuration, backup access and
   reporting channels. Verify that each incoming operator can use their own
   account. Have them recover a checkout from the
   [public source archive](https://github.com/scoifa/infra/blob/HEAD/docs/source-recovery.md)
   and locate the separately held records for private configuration, service
   data and GitHub settings. For Discord, confirm who owns Shaky and Whacky,
   where approved deployment records are held, and who can rehearse command
   registration or provisioning in a disposable guild.
4. Transfer custody of equipment and shared recovery material securely.
   Remove departing operators’ access and review any secrets or tokens
   they could access. Record completion and outstanding access changes.
5. If there is no successor for a managed service, arrange export and a
   shutdown with its users. Record where to find the code and runbooks.
