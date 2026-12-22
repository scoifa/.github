# Engineering checks and review

See the [rollout matrix](engineering-quality-rollout.md) for repository PRs,
coverage baselines and remaining App setup.

## Open a pull request

Run the checks in the repository README. Explain what changed and include the
checks you ran and anything a reviewer still needs to verify. A red check has a
log under **Checks**. Ask a maintainer in the PR if a repository setting or an
external service prevents you from running it.

Once the CodeRabbit configuration lands, comment `@coderabbitai review` on
the pull request to request a review. Automatic review is disabled to keep
comments manageable and work within the installed plan. If a manual request
hits a usage or permission limit, ask a maintainer for review. Maintainers own
approval and merge decisions. Bot findings are suggestions to verify.
[CodeRabbit commands](https://docs.coderabbit.ai/guides/commands)

Ask before publicly recognizing a contributor. Once they agree, request
recognition with a comment such as
`@all-contributors please add @GITHUB-LOGIN for code, doc, and test`, replacing
`GITHUB-LOGIN` with their account. Common contribution types include
`code`, `doc`, `test`, `design`, `research`, `infra`, `mentoring`,
`community`, and `bug`. Review the resulting README change like any other
pull request. Contributions can be recognized without personal details or
a public leaderboard. [All Contributors types](https://allcontributors.org/en/emoji-key/)

Size and area labels are generated from the changed paths and changed line
count. Repository labels such as readiness, assignee, and reviewer are managed
separately. The **Triage pull requests** workflow starts when GitHub requests
an **Engineering quality** run for a PR. It uses the default branch workflow
and reads only GitHub metadata. It skips closed or outdated requests and
branches with more than one open PR. It never checks out code, reads a cache
or downloads artifacts. Keep the trigger in sync if you rename the quality
workflow.

To verify a caller update, open a subsequent PR and compare its changed paths
and line counts to the size and area labels. Check the triage run in Actions
on the default branch. The run that opens the caller update still uses the
previous version. Keep [GitHub's default event policy](https://docs.github.com/en/actions/reference/security/securely-using-pull_request_target)
in place.

## Maintain the checks

Review and land the shared workflows and `renovate-base.json` in
`scoifa/.github` before landing the consumer PRs. Reusable workflows are pinned
to a full commit SHA. Review reusable workflow changes and check their
permissions before updating the consuming pins. Each external Action pin
records its upstream version in the workflow. The shared checkout and Nix
installer pins resolve to checkout v6.1.0 and install-nix-action v31.11.5.
The common linters come from a
pinned Nixpkgs revision. Keep repository-specific tests, restore rehearsals,
architecture builds and deployments in the repository that owns them.

- **Workflow and shell checks.** Actionlint checks workflow syntax and
  expressions. Zizmor performs offline high-severity checks. The single
  documented metadata-trigger exception applies to PR labels. ShellCheck
  covers tracked shell scripts. The Cluster rehearsal also checks its local
  shell workflow.
- **Dependency and Go checks.** Dependency Review reports high-severity
  dependency changes on eligible PRs, subject to dependency graph support.
  Govulncheck reports reachable findings from the public Go vulnerability
  database on main-branch pushes, including each Services module. The pinned
  Go 1.26 scanner toolchain matches the current package builds. Both reports
  are advisory while maintainers verify the signal and supported manifests.
- **Coverage.** PR tests save coverage for seven days as an Actions artifact.
  Codecov uploads on default-branch pushes through GitHub OIDC. The upload
  uses no repository secret. The five repositories were visible but inactive
  in Codecov at the rollout audit. Verify their App access and confirm
  activation and the expected flags on the first successful upload.
  Services publishes `go-root` and `go-status-service` separately.
  Website publishes `python-tooling` for its Python validation and smoke
  tooling only. Coverage statuses are informational while baselines are
  established. [Codecov Action](https://github.com/codecov/codecov-action)
- **SonarQube Cloud.** The seven configured projects exist under organization
  `scoifa`. The first CI scan needs a maintainer with Sonar project analysis
  permission and GitHub repository settings access. Disable Sonar's automatic
  analysis for the selected project before enabling CI analysis. Store an
  analysis token in that repository's `SONAR_TOKEN` Actions secret, then set
  the repository variable `SONAR_CI_ENABLED` to `true`. This opts into
  default-branch coverage and replaces automatic PR analysis for that project.
  Check the first
  default-branch scan and verify source and coverage scope in Sonar. If the
  App cannot see the repository or report its result, the organization owner
  should check its selected repositories and permissions. Fork PRs neither run
  the scanner nor get its token. Infra scans shell and workflow YAML. Cluster
  also scans deployment configuration. Sonar does not provide native Nix
  analysis, and the local flake checks still apply.
  [Analysis methods](https://docs.sonarsource.com/sonarqube-cloud/analyzing-source-code/concepts)
  [Supported languages](https://docs.sonarsource.com/sonarqube-cloud/analyzing-source-code/languages)
- **GitHub security.** Enable and verify secret scanning, push protection and
  Dependabot alerts on public repositories. Manage alerts in the Security
  tab and follow the [security policy](../SECURITY.md) for private reporting.
  CodeQL default setup covers the Go repositories and Website; verify detected
  languages and successful analyses before relying on it. Keep security
  findings and sensitive reproduction details in the appropriate private area.

## Review automated dependency updates

Renovate uses weekly maintenance during Monday morning Asia/Kolkata, with one
new PR per hour and two open update PRs per repository under normal limits.
Routine updates are grouped by ecosystem. Major versions require explicit
Dependency Dashboard approval and no updates are automatically merged.
Dependabot vulnerability alerts stay enabled. Renovate owns routine update PRs
and there is no competing Dependabot version-update configuration.
Security advisories should be triaged promptly through GitHub Security.

The Nix manager is opt-in and experimental. Review `flake.lock` changes with
`nix flake check --all-systems --no-build --no-update-lock-file`, and run
`nix build --no-update-lock-file` for affected packages. When a Go dependency
changes in Discord, Compute, or scoifactl, verify the `buildGoModule`
`vendorHash`. If it is stale, temporarily use `lib.fakeHash` or
`pkgs.lib.fakeHash`, as appropriate to the flake, run the build, then set the
expected hash from the mismatch and rebuild before approval. Never commit a fake
hash. Review both Services Go modules independently. Cluster's local
`:dev` images and pinned source revision files in `integration/` remain
operator-maintained unless Renovate explicitly extracts them.

When Website updates Python coverage, verify the hash of the selected PyPI
wheel in `scripts/requirements-coverage.txt` and rerun the tests and XML
export. GitHub Actions updates must preserve full commit pinning. Check release notes
and the upstream tag-to-commit mapping before approving the PR. Review lockfile
and container digest changes with the corresponding package or rehearsal.
[Renovate Go manager](https://docs.renovatebot.com/modules/manager/gomod/)
[Experimental Nix manager](https://docs.renovatebot.com/modules/manager/nix/)

## Tools to evaluate after the initial rollout

Trivy would add OS package and OCI image visibility beyond Go analysis. Evaluate
it on the existing Services image build and review database cost and triage
before adding a required check. OpenSSF Scorecard is useful for periodic
repository posture review after rules and checks stabilize. Start with
`gofmt`, `go vet`, race tests, CodeQL and govulncheck. Evaluate narrow
golangci-lint rules if a concrete finding is repeatedly missed.
