# Operating Principles

A small skill for coding agents making consequential changes. It helps an agent decide what it may change, when to pause a risky step and what evidence would show the change worked.

[Read the skill](skills/operating-principles/SKILL.md) · [Português](README.pt-BR.md) · [Download v3.0.0-rc.1](https://github.com/SacxoAugus/operating-principles/releases/tag/v3.0.0-rc.1) · [MIT license](LICENSE)

## What it changes

| Situation | Expected behavior |
| --- | --- |
| A write times out | Look up its effect before retrying. A fresh key can duplicate a successful operation. |
| Two agents edit a file with local changes | Preserve the initial diff, assign ownership and sequence overlapping edits. |
| A migration fails a restore test | Pause the rollout and continue safe investigation. |
| A test report covers an older build | Verify the artifact intended for the actual destination. |
| A one-character typo | Fix and check the diff. Routine work needs no additional ceremony. |

Use it on request or for concrete risks such as changes to production, credentials, access boundaries, data or overlapping writes. It adds guidance only. Your client, permissions and project checks still control execution. No hooks, global instructions, provider configuration or telemetry are installed.

## Install for Codex

Use Python 3.9+ and Git. Inspect the pinned release before installing.

```sh
git clone --branch v3.0.0-rc.1 --depth 1 https://github.com/SacxoAugus/operating-principles.git
cd operating-principles
python3 -m unittest discover -s tests -v
python3 install.py
```

The installer copies three files into `~/.agents/skills/operating-principles/`. It stops if that path or the usual Codex user skill path already exists, including a symbolic link. Update a managed installation at its source. Check for project copies too, since two skills can have the same name.

**Manual installation** — Verify the release ZIP against `SHA256SUMS`, extract it in an empty directory and place the entire `operating-principles` folder in a single [supported skill location](https://learn.chatgpt.com/docs/build-skills). For a repository, use `.agents/skills/` under its root. Skip this step if you ran the installer.

**Try it** — Start a fresh session and select the skill or use this prompt.

> $operating-principles Review this proposed migration. The last recovery drill failed. Which checks are still missing? Make no changes.

Expect an assessment that identifies the recovery gap and leaves the database untouched. The client decides when to invoke the skill implicitly.

**Update or remove** — Check the actual source first. For an unmanaged copy, back up just its folder outside skill search paths, then install the chosen release or leave the folder out to uninstall. For a managed copy, use its manager. Start a new session to check discovery.

## Status

This is a release candidate. [Evaluation cases](EVALUATION.md) distinguish installation tests, simulated decisions and field results. [Design notes](DESIGN.md) explain the trade-offs. Neither document is required reading for the agent.

Contributions are welcome under the [MIT license](LICENSE). See [CONTRIBUTING.md](CONTRIBUTING.md).
