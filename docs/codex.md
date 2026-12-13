# Codex tooling for SCOIFA

The Git repositories contain the project instructions and checks. Optional
Codex extensions can help review work. The build and deployment steps work
from the repository guides.

## Reviewed setup

| Tool | Reviewed version or revision | Use |
| --- | --- | --- |
| Ponytail | 5.4.0, marketplace at `5cc61361772831d090f2f4c37129580d3be692ff` | Use the review and audit skills to find avoidable code and dependencies. Preserve accessibility, security and useful checks. |
| Elephant-Goldfish Model | 0.2.0, marketplace at `0ea9ff6db731676878ede3385cf99a2e4fdf0c16` | Choose the appropriate review phase for a consequential proposal. Give each independent reviewer a fresh conversation, the design document and the review standard. Keep the workflow’s approval checkpoints. |
| heydamir Unslop | `896748a3220f50b16070b065941d9abba9e9b4f3` | Review typography, spacing and accessibility in the browser. Preserve the lightweight site and its academic identity. |

These installations were verified with Codex CLI 0.177.4. Open a fresh
session to discover newly installed skills. The bundled Ponytail hooks
and the community repository’s [local hooks](../.codex/hooks.json)
are subject to Codex’s built-in `/hooks` review. The community hooks read
the roadmap, check obvious command patterns and report local state.
After an edit, the post-tool hook checks the staged and unstaged diffs and
points to the relevant Git command when a check reports a finding or fails.
Use them alongside the project’s approval and permission rules.
[Codex plugin documentation](https://learn.chatgpt.com/docs/plugins) ·
[Codex hook review](https://learn.chatgpt.com/docs/hooks#review-and-trust-hooks)

The three local reviewer profiles use the [four-field handoff](../AGENTS.md).
Once trusted, the subagent stop hook requests one revision for missing fields.
It flags any remaining gap for the maintainer. Run the handler tests with
`python -B -m unittest discover -s .codex`.
[Codex subagent stop hook](https://learn.chatgpt.com/docs/hooks#subagentstop)

Use the existing GitHub integration when account access is authorized, and
public Git and upstream documentation for unauthenticated inspection.
Browser checks can use a fresh local Playwright browser context. Context7
and Agent Reach are optional for research gaps. The current static website
and NixOS documentation can use official public sources. The heydamir
Unslop skill covers interface design. The separate adamholter skill of the
same name covers writing, and the Matt Pocock and Superpowers collections
offer overlapping debugging and review workflows. Add a skill when a
specific gap justifies it.
[Agent Reach installation](https://github.com/Panniantong/Agent-Reach/blob/main/docs/install.md) ·
[Matt Pocock skills](https://github.com/mattpocock/skills) ·
[Superpowers](https://github.com/obra/superpowers) ·
[adamholter Unslop](https://github.com/adamholter/unslop)
