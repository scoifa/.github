# Pilot proposal · Society website publishing and handover

Start with one volunteer student society that needs a public page for a
specific activity, recruitment period, or project. The hypothesis is that
publishing and updating a page that next semester’s officers can take over
is difficult, even when hosting is available. Demand and the local
publishing options still need to be established with students.

## Choose a workload

| Candidate | What would make it useful | First test |
| --- | --- | --- |
| Society publishing and handover | Officers have a public page to publish, and keeping it current across officer changes takes effort. | Observe two officers publishing and transferring an update using the starter. |
| Society or project directory | Students need one place to find groups or projects, and those groups can keep entries current. | Ask what students cannot find today and who could verify updates each term. |
| Campus resource guide or technical documentation | The same questions recur, and students can verify answers and maintain links. | Collect recurring questions and test one reviewed page with its intended readers. |
| Small internal app | A group has a recurring task that its existing tools cannot support. | Observe the task and its data requirements before considering accounts or software. |

Berkeley’s OCF shows what student group web hosting can offer when there is
capacity to operate it. Stanford’s guidance for student organizations starts
with the group’s needs and the tools it can maintain. For SCOIFA, compare
the society’s current channel or college-provided option with the public,
portable GitHub Pages workflow. A channel that already covers the publishing
and handover task is sufficient. The pilot tests whether a starter and
guided handover close a confirmed gap in editing, ownership, or continuity.
[OCF web hosting](https://docs.ocf.berkeley.edu/user-docs/services/web/) ·
[Stanford student organization website guidance](https://ose.stanford.edu/student-orgs/policies/operational/marketing-and-promotion/websites) ·
[GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages)

## Run the pilot

1. Use the [first-session plan](first-session.md) with two volunteer editors.
   Ask each to show how they would publish, update and hand over the page
   today, including through any available college option. Record the intended
   audience, how the society will judge usefulness, and time and help needed
   for each task. If an existing option meets the need for both editors, use
   it. Choose Pages only after recording the gap and checking whether both
   editors can maintain a public repository.
2. If there is a gap, prepare one static page with the society’s public
   description, an approved announcement or project link, and a public
   contact channel the society controls. Use the
   [student publishing guide](https://scoifa.github.io/website/publish/)
   and the starter from the website checkout for the rehearsal. Use sample
   content. Get the society’s approval before publishing its material and
   the founder’s approval before sending a request or publishing on
   SCOIFA’s behalf.
3. Use a society-controlled repository when available. Agree who can change
   Pages settings and grant or remove editor access. If a named officer
   owns the repository, agree how the society can transfer it to the next
   officer. Use separate accounts. Give the second editor the source and
   the publishing guide’s **Hand over and recover** section. Observe them
   update and recover a rehearsal copy without help from the primary editor
   or facilitator.
4. After two weeks, ask whether the page met the original need and whether
   the society wants to maintain it. Record elapsed time, help needed, the
   independent update and recovery outcomes, and the society’s assessment
   against its original success measure. Record rehearsal results if
   publication approval is pending and leave public usefulness unverified.
   Keep notes free of personal identifiers and use the
   [student needs form](https://github.com/scoifa/.github/issues/new?template=student-need.yml)
   for a recurring problem.

## Operating limits and decision

The pilot uses one static site on the hosting provider’s default subdomain.
GitHub Pages supports free publishing from a public repository. Budget one
35-minute setup session and roughly 15 minutes of follow-up per week during
the pilot. Supply a browser, GitHub access and an internet connection.
Hosting on GitHub Pages keeps the pilot independent of campus hardware.
[GitHub Pages availability and usage limits](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits)

Use authorized public material. Keep student IDs, private contact details,
internal sign-ups, unpublished coursework and credentials in their existing
approved channels. The page uses static files. GitHub Pages logs visitors’
IP addresses for security purposes. Have the society designate a primary
editor and a second editor. The repository owner can restore a known-good
revision after a failed deployment. For exposed private material, pause
publishing and coordinate remediation with the affected people, including
copies in Git history or public issues. If the society retires the page,
the owner can export the source and disable publishing. SCOIFA’s
facilitator helps with the first session and the handover rehearsal.
[GitHub Pages data collection](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages#data-collection)

Continue with the same scope if the initial need is confirmed, both editors
can use the written instructions, the page serves the group’s stated
purpose, and the second editor can update and recover it. Pause if use or
editor ownership is unclear, a privacy concern emerges, or follow-up exceeds
the time budget. Give the group its source and instructions at the end.
Evaluate SCOIFA-managed hosting separately if multiple groups report an
unresolved need that the current tools and guide cannot cover.

## Rehearsal evidence

A dry run with two synthetic editor identities used separate local Git
checkouts. The second editor updated the starter heading and restored the
earlier file in a new commit. All three versions served successfully under a
local project URL, and the restored file matched the original byte for byte.
GitHub Pages access, deployment and student usefulness remain to be verified
during the authorized trial.
