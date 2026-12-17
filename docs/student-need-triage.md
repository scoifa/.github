# Triage student computing needs

Review submissions from the [student needs form](https://github.com/scoifa/.github/issues/new?template=student-need.yml)
when checking new issues. The form records the task, what the student tried
and what outcome would help. Ask one focused follow-up if those fields leave
you unsure which problem to solve.

## Choose the next step

1. **Check what can be shared.** For personal information in a public issue,
   follow the [privacy notice](../PRIVACY.md). Contact a maintainer through
   an existing private channel and avoid quoting the affected text. Send
   security reports to [private reporting](../SECURITY.md).
2. **Try an existing answer.** Link the specific guide or tool and explain
   one first step. Ask whether it addresses the original task. Close the
   report with the answer when it resolves the need. If an instruction fails,
   link the issue in the repository that maintains it and say where the
   reporter can follow the fix.
3. **Group repeats.** Search open needs for the same outcome and constraints.
   Add a sanitized summary to the issue that already tracks the need and link
   reports that are safe to share. Close a duplicate with a pointer to that
   issue so people know where the discussion continues. Keep recurring but
   distinct constraints in the summary so they survive triage.
4. **Propose a small experiment when a gap remains.** Record the student
   task, what existing options missed, a success measure and who could run
   the experiment. Follow the [roadmap’s pilot process](../ROADMAP.md#decide-whether-to-pilot-a-service)
   before offering a managed service. Keep the issue open until it has a
   working answer, a linked follow-up or a recorded decision to stop.

## Rehearse with a sample

Use this example in a scratch document.

| Form field | Sample response |
| --- | --- |
| What are you trying to do? | Keep a student group’s information page online through an editor handover. |
| What have you tried so far? | The current editor can upload a page. The successor has never updated it. |
| What would a useful outcome look like? | The successor independently publishes a small update and verifies it while signed out. |

Check the guide’s [handover instructions](https://scoifa.github.io/website/publish/#handover)
first. If they resolve the need, link them and record confirmation. If the
same gap recurs after people try those steps, group it with the
[publishing pilot](https://github.com/scoifa/.github/issues/7) and describe
the open question. A public summary could read as follows.

> A recurring task is handing off a student group’s page to a new editor.
> The guide covers sharing ownership and publishing details. We still need
> evidence that a successor can update and verify a page independently.

Record confirmed outcomes in the [project update](project-update.md) only
when the reporting window and evidence are available.
