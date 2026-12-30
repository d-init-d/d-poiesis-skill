# D Poiesis

**English** · [Tiếng Việt](README.vi.md) · [Download skill](https://github.com/d-init-d/d-poiesis-skill/releases/download/v1.0.0/d-poiesis.zip) · [Release notes](https://github.com/d-init-d/d-poiesis-skill/releases/tag/v1.0.0) · [License](LICENSE)

![D Poiesis · Creativity, Voice, Constraints](https://raw.githubusercontent.com/d-init-d/d-poiesis-skill/9cee91668c250e5d8407449833a5c07d8a28b05b/docs/assets/d-poiesis-readme.png)

[![v1.0.0 Stable](https://img.shields.io/badge/release-v1.0.0-24653f.svg)](https://github.com/d-init-d/d-poiesis-skill/releases/tag/v1.0.0)
[![License CC BY-NC 4.0](https://img.shields.io/badge/License-CC%20BY--NC%204.0-lightgrey.svg)](LICENSE)

**Find a different way forward while keeping what matters.**

D Poiesis is an [Agent Skill](skills/d-poiesis/SKILL.md) for breaking out of repetitive ideas, editing without losing the writer’s voice, and choosing between options when time, cost, or permissions limit what you can do.

Tell your agent what must stay fixed and what it can change. For open questions, D Poiesis looks for the assumption that makes one approach work better than another. For a straightforward task, it goes straight to the answer.

## See it in action

> Use d-poiesis. Customers keep calling our repair shop to ask if their car is ready. We can only change the paper slip we give them at drop-off. Write two alternatives and tell me when to use each.

**Two ways to write the slip**

| What drives the calls? | What to print |
| --- | --- |
| Customers need a time to plan around. | “Estimated pickup window: [day, time range]. Earliest time to check on progress: [time].” |
| Customers are unsure whether work can proceed. | “Before repairs begin: ☐ Your approval is still needed for [item]. ☐ You’ve already approved the work listed here.” |

The first version gives the customer a time to check in. The second tells them whether the next move is theirs. If the shop can’t estimate pickup until inspection, the first version is premature.

**Try a writing task**

> My last three stories all end with a letter explaining what happened. Keep the clipped first-person voice. Write a two-sentence opening in which a sound changes what the narrator can do. Return only the prose.

[More worked examples](docs/examples.md) · [How D Poiesis preserves voice](skills/d-poiesis/references/voice.md)

## Get started

1. Download and extract [d-poiesis.zip](https://github.com/d-init-d/d-poiesis-skill/releases/download/v1.0.0/d-poiesis.zip). If you cloned the repository, use `skills/d-poiesis/`.
2. Copy the entire `d-poiesis/` folder into the directory for your agent, relative to the project root. Agents sharing a directory need only one copy.
3. Start a new session in the project. Check that the agent lists the skill, then ask it to **use d-poiesis** with your brief.

| Agent | Project directory |
| --- | --- |
| Antigravity, Codex, Gemini CLI, OpenCode | `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| VS Code with GitHub Copilot | `.github/skills/` |

**Using a plain chat?** Copy the body of [SKILL.md](skills/d-poiesis/SKILL.md) after the opening metadata block into a fresh conversation, then add your request. The skill itself requires no Python, network access, or additional account.

<details>
<summary>Optional installer and build instructions</summary>

Run these commands from the source root with Python 3.10 or later. Use an existing, trusted project. Replace `codex` with `antigravity`, `gemini`, `opencode`, `claude`, or `copilot` as needed.

```sh
python3 tools/install.py codex --project "/path/to/demo"
python3 tools/install.py codex --project "/path/to/demo" --apply
```

Review the preview before running the second command. The installer creates a missing skill, reports an identical copy, and refuses conflicting files, symbolic links, or reparse points. If a file blocks the target path, choose another project or resolve the conflict before trying again.

To run the tests and build both archives, choose an output directory that does not yet exist.

```sh
python3 -B -m unittest discover -s tests -v
python3 -B tools/package.py ./dist
```

The build produces the standalone skill, a source archive with documentation and tests, and `SHA256SUMS`. The [v1.0.0 release](https://github.com/d-init-d/d-poiesis-skill/releases/tag/v1.0.0) contains the original downloads and their checksums.

</details>

## How it works

- [Reframe the problem](skills/d-poiesis/references/moves.md). Change one assumption and check whether that would change the action, the outcome, or both.
- [Preserve the voice](skills/d-poiesis/references/voice.md). Keep the speaker’s rhythm, facts, and commitments intact when editing.
- [Check the evidence](skills/d-poiesis/references/evidence.md). Separate known facts from assumptions and identify what would change the decision. The skill itself does not launch processes, send data, or retain a history.

The [host guide](docs/hosts.md) and [guide to comparing independent drafts](docs/separate-sessions.md) are in Vietnamese.

## Evaluation

We compared the v1.0.0 skill with a short prompt on **156 Vietnamese tasks** using Gemini Neon via AGX. The largest gain came on the 36 open-ended tasks, where mean utility rose by **0.361 points**.

| Measure | Short prompt | D Poiesis |
| --- | ---: | ---: |
| Mean utility (0–3) | 2.455 | 2.590 |
| Tasks meeting all constraints | 151/156 | 156/156 |
| Voice match (1–5, 11 tasks) | 4.23 | 4.50 |
| Blocking failures observed | 0 | 0 |

The overall gain was **0.135 points** (95% confidence interval 0.080 to 0.201), below the research target of 0.20. The release uses the same skill as RC4.

Two sessions scored the answers blind, with a third resolving disagreements. Generation and scoring used the same model, and 69 tasks had appeared in an earlier trial. This evaluation did not measure cost, automatic activation in individual apps, or performance on other models.

[Development evaluation](eval/README.md) · [Early observations](docs/observations.md) · Both in Vietnamese

## License

D Poiesis is available under [Creative Commons Attribution-NonCommercial 4.0 International](LICENSE) (`CC-BY-NC-4.0`). You may share and adapt it for non-commercial purposes with attribution. When sharing, link to the [license](https://creativecommons.org/licenses/by-nc/4.0/) and indicate any changes. For commercial use, obtain separate written permission from the rights holder.
