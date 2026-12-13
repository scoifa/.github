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
- Use named GitHub accounts with two-factor authentication and give each
  contributor the minimum access their role needs. Keep local recovery codes,
  physical access details, access lists and secret locations private.
- For an incident, record the affected service, timeline, containment,
  recovery and follow-up in a private record. Make a public summary only
  after sensitive details have been removed and affected people can be
  contacted appropriately. See [security reporting](../SECURITY.md).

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
   data and GitHub settings.
4. Transfer custody of equipment and shared recovery material securely.
   Remove departing operators’ access and review any secrets or tokens
   they could access. Record completion and outstanding access changes.
5. If there is no successor for a managed service, arrange export and a
   shutdown with its users. Record where to find the code and runbooks.
