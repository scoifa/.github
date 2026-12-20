# Engineering automation rollout

This is the initial rollout snapshot. Follow the pull requests and Actions runs
for the current state. CodeRabbit, Renovate, Codecov, SonarQube Cloud and
All Contributors were already installed at the organization level. No new App installation or purchased plan was required. CodeRabbit is
installed across all repositories. The other four use selected repositories,
and their full repository selection needs review by an App manager.

All nine PRs include repository-specific CodeRabbit guidance, Renovate policy,
All Contributors configuration, shared workflow checks and automatic size and
area labels. GitHub secret scanning, push protection and Dependabot
vulnerability alerts were enabled and verified in each repository. CodeQL
default setup produced analyses in Discord, Compute, scoifactl, Services and
Website. Approval and merges remain with maintainers.

| Repository and PR | Configured in addition to common checks | Local verification | Hosted runs |
| --- | --- | --- | --- |
| [.github #27](https://github.com/scoifa/.github/pull/27) · [66bf219](https://github.com/scoifa/.github/commit/66bf2196a732f232cd62babb68baabdc8d5d27e9) | Shared workflows and preset, shell and workflow lint, contributor guide | 7 contribution-hook tests | [Engineering quality](https://github.com/scoifa/.github/actions/runs/50644545271) |
| [discord #26](https://github.com/scoifa/discord/pull/26) · [169fa7e](https://github.com/scoifa/discord/commit/169fa7ef8289284b1b27d8f9ad7b40200241af11) | Go coverage, Sonar, CodeQL, Dependency Review and govulncheck | 55.5% Go, configuration validation, Nix package | [Engineering quality](https://github.com/scoifa/discord/actions/runs/50644572563), [Verify](https://github.com/scoifa/discord/actions/runs/50644572583) |
| [compute #19](https://github.com/scoifa/compute/pull/19) · [a84434f](https://github.com/scoifa/compute/commit/a84434fdf0811ee75edd8dcc740753f6652ce812) | Go coverage, Sonar, CodeQL, Dependency Review and govulncheck | 39.2% Go, two-worker interruption and recovery | [Verify](https://github.com/scoifa/compute/actions/runs/50644572231), [Engineering quality](https://github.com/scoifa/compute/actions/runs/50644572190) |
| [scoifactl #20](https://github.com/scoifa/scoifactl/pull/20) · [3f5e1a1](https://github.com/scoifa/scoifactl/commit/3f5e1a1af3eb4dd23dd2c772b31742a037dc89cb) | Go coverage, Sonar, CodeQL, Dependency Review and govulncheck | 68.2% Go, architecture build, network dependency finding | [Engineering quality](https://github.com/scoifa/scoifactl/actions/runs/50644573428), [CLI](https://github.com/scoifa/scoifactl/actions/runs/50644573395) |
| [services #31](https://github.com/scoifa/services/pull/31) · [544e0c4](https://github.com/scoifa/services/commit/544e0c4a3a76e5bf5cbfcfa0aad16be73fae298b) | Coverage by module, Sonar, CodeQL, Dependency Review and govulncheck | 52.3% root Go and 60.0% Status Service Go | [Service prototypes](https://github.com/scoifa/services/actions/runs/50644573427), [Engineering quality](https://github.com/scoifa/services/actions/runs/50644573268) |
| [infra #35](https://github.com/scoifa/infra/pull/35) · [d57ea43](https://github.com/scoifa/infra/commit/d57ea436838fb8f69353079de73e9f51b7d8a776) | ShellCheck, experimental Nix manager, Sonar for shell and workflow YAML | Nix evaluation, restore drill, shell parser fixture | [Infrastructure](https://github.com/scoifa/infra/actions/runs/50644101646), [Engineering quality](https://github.com/scoifa/infra/actions/runs/50644101838) |
| [cluster #13](https://github.com/scoifa/cluster/pull/13) · [582a74c](https://github.com/scoifa/cluster/commit/582a74cc6a2459858fbc5ec9e88551d9a961526e) | Kubernetes image discovery, experimental Nix manager, Sonar for manifests and scripts | Both Kustomize overlays, hosted k3d rehearsal | [Cluster integration](https://github.com/scoifa/cluster/actions/runs/50644101516), [Engineering quality](https://github.com/scoifa/cluster/actions/runs/50644101551) |
| [website #37](https://github.com/scoifa/website/pull/37) · [6844707](https://github.com/scoifa/website/commit/6844707fe5086feae2695803c27328a70d6e7f78) | Python coverage, Sonar, CodeQL and Dependency Review | 62% Python validation tooling, link and JS syntax checks | [Website](https://github.com/scoifa/website/actions/runs/50644435708), [Engineering quality](https://github.com/scoifa/website/actions/runs/50644436000) |
| [workshops #30](https://github.com/scoifa/workshops/pull/30) · [7edcc68](https://github.com/scoifa/workshops/commit/7edcc68b81c392b78a247897cc576c3a701820a4) | Workflow checks and Actions updates, review and recognition config | Workflow lint. Teaching examples outside Sonar scope | [Engineering quality](https://github.com/scoifa/workshops/actions/runs/50643954685) |

Go coverage measures statements from the race-test runs. Website measures
Python validation-tooling statements and branches. It does not measure browser
behavior or frontend coverage. Coverage thresholds remain informational.

Local verification also covered all nine CodeRabbit schemas, the Renovate
preset and repository configs, Codecov YAML for five upload workflows,
Actionlint, ShellCheck for tracked scripts, offline high-severity Zizmor,
and secret scanning of the proposed changes. A mocked PR label fixture passed
rename handling, manual-label preservation and repeat execution. Renovate's
local extraction confirmed both Go modules and Dockerfiles in Services,
Kubernetes and Nix files in Cluster, and the hashed Python requirement in
Website. Hosted Renovate resolution will follow the preset merge.

## Maintainer and owner work

1. Review and land the organization PR before the consumers. Keep branch
   protection and required human reviews in place.
2. Confirm App scope and the first trusted runs in
   [the rollout issue](https://github.com/scoifa/.github/issues/28).
   Codecov showed all five repositories as inactive at the audit. Verify
   activation and the first OIDC upload and expected flags. Existing
   SonarQube Cloud PR analysis ran for the seven configured projects.
   Maintainers can keep automatic analysis or opt in to the new
   default-branch scanner by following the [engineering guide](engineering-quality.md).
3. Follow the [Services image-scanning issue](https://github.com/scoifa/services/issues/32)
   for OS package coverage. The local Docker socket was unavailable during
   verification. The Services and Cluster workflow links show hosted container
   and rehearsal results.
4. Review the [scoifactl network dependency update](https://github.com/scoifa/scoifactl/pull/21).
   Govulncheck with Go 1.26 reported seven reachable dependency advisories in
   its baseline. The same scan was clear after the dependency update. The
   other four Go module scans were clear at baseline.

The optional report exporters and the privileged metadata-only labels run
from the default branch once the corresponding configuration is merged.
Nix-specific analysis still relies on pinned flake checks, and Nix dependency
automation remains experimental. No deployment or branch-protection change
was made.
