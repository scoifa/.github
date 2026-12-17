# Run a first contribution session

Use this 35-minute session to help participants find a task they can start,
explain a focused diff and respond to a review request. Bring a browser and
the [contribution guide](../CONTRIBUTING.md). Participants who want hands-on
PR practice also need a GitHub account and a disposable or approved training
repository with a README. The optional Git route needs Git 2.28 or later and
a writable practice directory.

## Before the session

- Open the [good first issue queue](../CONTRIBUTING.md#find-an-issue) and pick
  a real example. Start with the [terminal workshop issue](https://github.com/scoifa/workshops/issues/1).
  If it is assigned, blocked or closed, use it to show that state and pick
  an available example from the queue.
- Prepare a sample README and a private scratch document. Ask participants to
  rehearse claims, blocker questions and handoffs in the scratch document.
  Use a real issue thread when someone actually intends to take the task.

## Agenda

| Time | Activity | What to look for |
| --- | --- | --- |
| 5 minutes | Find a task through the issue queue and read its expected result, assignee, labels and latest comments. | The participant can say whether the task is available and what might block it. |
| 5 minutes | Draft a claim and a blocker question in the scratch document. | The claim names a first step. The question names the uncertainty before work starts. |
| 15 minutes | Run the [browser PR workshop](https://github.com/scoifa/workshops/blob/main/first-pull-request/README.md) through the first diff. Without a practice repo, use the sample README in the scratch document and ask the participant to identify the base, topic branch, intended diff and test evidence. | The participant can show what changes and how it was checked. |
| 10 minutes | Give the sample review request, revise the change and write a reply. In a practice PR, show the follow-up commit in the same PR. | The reply explains the edit and what was checked again. |

For the Git route, use the [two-commit exercise](https://github.com/scoifa/workshops/blob/main/git-fundamentals/README.md)
before the session or replace the browser editing segment with staging and
inspection in a local repository. Use the final diff as the example for
explaining what a reviewer would see.

## Rehearsal prompts

- **claim** — i can draft the practice-folder exercise. i’ll start by
  testing the commands from an empty folder.
- **blocker** — should the first exercise assume bash, or should the commands
  work in any posix shell?
- **review request** — add a check that shows the exercise created the
  expected files.
- **review reply** — added the expected file list and ran the commands in a
  fresh directory to verify it.

Let participants close their sample PRs and clean up branches they own. For
real work, link the PR from the issue or use the [handoff steps](../CONTRIBUTING.md#claim-or-release-a-task)
if the person needs to release the claim.

## Record the outcome

Record the number of participants who found a suitable task, explained a
diff, and showed or described a follow-up. Capture where people got stuck
and the next change to the guide or workshop that would help. Leave names,
account handles and practice repository links out of shared notes. File an
issue for a reproducible problem in the repository that owns the material.
