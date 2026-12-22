# Contributing to SCOIFA

Students of all experience levels are welcome. You can improve a runbook, test
the website with a keyboard or screen reader, or propose a change to how we
run the collective. Follow the [Code of Conduct](CODE_OF_CONDUCT.md) in all
project spaces. The [documentation hub](https://scoifa.github.io/website/docs/)
links to the guides maintained by each repository.

## Find an issue

Start with the [good first issues](https://github.com/search?q=org%3Ascoifa+is%3Aissue+is%3Aopen+no%3Aassignee+label%3A%22good+first+issue%22+-label%3Ablocked&type=issues)
or browse [unassigned issues marked `help wanted`](https://github.com/search?q=org%3Ascoifa+is%3Aissue+is%3Aopen+no%3Aassignee+label%3A%22help+wanted%22+-label%3Ablocked&type=issues).
Each issue lists what to deliver, the expected effort and any requirements.

| Interest | Where to start |
| --- | --- |
| New to open source | Try the [browser checks below](#make-a-first-contribution) or pick a good first issue. |
| Linux and infrastructure | [Infrastructure issues](https://github.com/scoifa/infra/issues?q=is%3Aissue+is%3Aopen+no%3Aassignee+-label%3Ablocked) cover local labs, NixOS checks and recovery. [Cluster issues](https://github.com/scoifa/cluster/issues?q=is%3Aissue+is%3Aopen+no%3Aassignee+-label%3Ablocked) cover Kubernetes workloads and local rehearsals. |
| Command-line tooling | [scoifactl issues](https://github.com/scoifa/scoifactl/issues?q=is%3Aissue+is%3Aopen+no%3Aassignee+-label%3Ablocked) cover the Go CLI, diagnostics and shell integration. |
| Web development | [Website issues](https://github.com/scoifa/website/issues?q=is%3Aissue+is%3Aopen+no%3Aassignee+-label%3Ablocked) cover the public site and publishing guide. [Services issues](https://github.com/scoifa/services/issues?q=is%3Aissue+is%3Aopen+no%3Aassignee+-label%3Ablocked) cover local experiments. |
| Teaching | [Workshop issues](https://github.com/scoifa/workshops/issues?q=is%3Aissue+is%3Aopen+no%3Aassignee+-label%3Ablocked) welcome exercise writers and testers. |
| Design | [Accessibility issues](https://github.com/search?q=org%3Ascoifa+is%3Aissue+is%3Aopen+no%3Aassignee+label%3Aaccessibility+-label%3Ablocked&type=issues) are a starting point for design and usability work. |
| Discord tooling | Use the [Discord contributor guide](https://github.com/scoifa/discord/blob/main/CONTRIBUTING.md) to work on Shaky’s commands or Whacky’s guild provisioning with synthetic data. |
| Distributed computing | Browse [unassigned Compute issues](https://github.com/scoifa/compute/issues?q=is%3Aissue+is%3Aopen+no%3Aassignee+-label%3Ablocked) for Go, testing, and scheduling tasks. The [Compute contributor guide](https://github.com/scoifa/compute/blob/main/CONTRIBUTING.md) shows how to run two workers with synthetic data on one Linux machine. |
| Community organizing | [Community issues](https://github.com/scoifa/.github/issues?q=is%3Aissue+is%3Aopen+no%3Aassignee+-label%3Ablocked) cover onboarding, pilots and handovers. |

To propose new work, search for a related issue or pull request, then open an
issue in the [repository that owns the work](profile/README.md#get-involved).
Describe the problem, the smallest useful change, and how to verify it. For a
student computing need, use the [student needs form](https://github.com/scoifa/.github/issues/new?template=student-need.yml).

To suggest a hands-on session, use the
[workshop proposal form](https://github.com/scoifa/.github/issues/new?template=workshop-proposal.yml).
Keep live session planning in the proposal and link any writing or testing
task in [Workshops](https://github.com/scoifa/workshops/blob/main/CONTRIBUTING.md).
When changing teams, leave a [project handover worksheet](docs/project-handover.md)
so the next contributor can reproduce your work.

## Claim or release a task

1. Read the issue and its latest comments. Look for an existing claim, an
   assignee or the `blocked` label. Check **Relationships** for any issues
   that need to finish first.
2. Comment that you would like to work on the issue and describe what you
   plan to do first. Ask questions in that thread so future contributors can
   see the answer. Wait for a maintainer to confirm the claim if someone else
   is working on it or the scope is unclear.
3. Link your [pull request](#submit-changes) from the issue when it is ready
   for review. If you cannot finish, comment with what you learned, link any
   useful work, and ask the maintainer to release the assignment.

Maintainers confirm claims in the thread and assign them when GitHub permits.
Close an issue when its acceptance criteria are met. When work cannot start,
use `blocked` and note the prerequisite or required approval or hardware.
Once all prerequisites are met, clear the blocking labels and add `help wanted`
if the task is available.

## Make a first contribution

Try either of these checks with a browser. If you are helping a group get
started, use the [first contribution session](docs/first-contribution-session.md).

### Check the publishing guide with a keyboard

Open the [project publishing guide](https://scoifa.github.io/website/publish/)
and press Tab before clicking the page. **Skip to content** should appear
first. Press Enter to move to the main content, then use Tab and Shift+Tab
to move through the page. The focused item should stay visible.

### Check the one-file project starter

Ask a maintainer for the starter file, or use **Download index.html** if
your copy of the publishing guide offers it. Open the file in your browser.
The sample title **Campus Tree Guide** and page styling should load.
Choose **Try the project**. The address should end in `#try` and the
**Try it** section should be visible. Try it in a narrow browser window
or on a phone if you can.

### Share a result

For a problem, check [website issues](https://github.com/scoifa/website/issues)
for an existing report. Use the check name as the issue title and include the
page, browser, steps, expected result, and what happened. Share successful
checks with the session facilitator. Keep account names and other personal
details out of public notes.

### Explore the lab and roadmap

- Read the [roadmap](ROADMAP.md). Use the
  [student needs form](https://github.com/scoifa/.github/issues/new?template=student-need.yml)
  to describe a computing task you or your classmates struggle with.
- Try the [Nix checks and recovery exercise](https://github.com/scoifa/infra/blob/HEAD/docs/contributing.md)
  with a local Linux environment. The Raspberry Pi and operator credentials
  are unnecessary for this work.

## Submit changes

1. Choose the repository that owns the change. Search open issues and pull
   requests for related work. Use an issue to discuss substantial changes.
2. Work on a topic branch in a fork or clone. Keep commits focused and use
   subjects that describe what changed.
3. Run the checks in that repository's README. Open a pull request explaining
   the change, how you tested it, and anything a reviewer needs to verify.
4. Work through review feedback. For service or access changes, document
   ownership, deployment and rollback before asking for approval.

See the [engineering checks and review guide](docs/engineering-quality.md) for
reading CI results, requesting a bot review, and recognizing contributions.

Keep credentials, private user data and private network details out of issues,
pull requests and Git history. Use [private security reporting](SECURITY.md)
for technical security concerns and the [Code of Conduct](CODE_OF_CONDUCT.md)
for conduct concerns.
