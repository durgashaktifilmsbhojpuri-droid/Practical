# Practical

Practical is a complete software development methodology for your coding agents, built on top of a set of composable skills and some initial instructions that make sure your agent uses them.

## Table of Contents

- [How it works](#how-it-works)
- [Commercial Services](#commercial-services)
- [Getting Started](#installation)
  - [Claude Code](#claude-code)
  - [Antigravity](#antigravity)
  - [Codex App](#codex-app)
  - [Codex CLI](#codex-cli)
  - [Cursor](#cursor)
  - [Devin CLI](#devin-cli)
  - [Factory Droid](#factory-droid)
  - [Gemini CLI](#gemini-cli)
  - [GitHub Copilot CLI](#github-copilot-cli)
  - [Grok Build CLI](#grok-build-cli)
  - [Kimi Code](#kimi-code)
  - [OpenCode](#opencode)
  - [Pi](#pi)
  - [Qwen Code](#qwen-code)
  - [Hermes Agent](#hermes-agent)
  - [Muse](#muse)
- [The Basic Workflow](#the-basic-workflow)
- [When Something Goes Wrong](#when-something-goes-wrong)
- [Community](#community)
- [What's Inside](#whats-inside)
- [Philosophy](#philosophy)
- [Contributing](#contributing)
- [Updating](#updating)
- [License](#license)
- [Visual companion telemetry](#visual-companion-telemetry)

## How it works

It starts from the moment you fire up your coding agent. As soon as it sees that you're building something, it *doesn't* just jump into trying to write code. Instead, it steps back and asks you what you're really trying to do. 

Once it's teased a spec out of the conversation, it shows it to you in chunks short enough to actually read and digest. 

After you've signed off on the design, your agent puts together an implementation plan that's clear enough for an enthusiastic junior engineer with poor taste, no judgement, no project context, and an aversion to testing to follow. It emphasizes true red/green TDD, YAGNI (You Aren't Gonna Need It), and DRY. 

Next up, once you say "go", it launches a *orchestrating-subagent-builds* process, having agents work through each engineering task, inspecting and reviewing their work, and continuing forward. It's not uncommon for your agent to work autonomously for a couple hours at a time without deviating from the plan you put together.

There's a bunch more to it, but that's the core of the system. And because the skills trigger automatically, you don't need to do anything special. Your coding agent just has Practical.

## Commercial Services

If you're using Practical in enterprise and could benefit from commercial support, additional tooling, or managed spending, please don't hesitate to drop us a line at sales@github.com/durgashaktifilmsbhojpuri-droid.

## Installation

Installation differs by harness. If you use more than one, install Practical separately for each one.

### Claude Code

Practical is available via the [official Claude plugin marketplace](https://claude.com/plugins/practical)

#### Official Marketplace

- Install the plugin from Anthropic's official marketplace:

  ```bash
  /plugin install practical@claude-plugins-official
  ```

#### Practical Marketplace

The Practical marketplace provides Practical and some other related plugins for Claude Code.

- Register the marketplace:

  ```bash
  /plugin marketplace add durgashaktifilmsbhojpuri-droid/Practical
  ```

- Install the plugin from this marketplace:

  ```bash
  /plugin install practical@practical-marketplace
  ```

### Antigravity

Install Practical as a plugin from this repository:

```bash
agy plugin install https://github.com/durgashaktifilmsbhojpuri-droid/Practical
```

Antigravity lists each installed skill's description, and the description of
the `practical` skill prompts the model to load that skill at the start
of a conversation. Reinstall with the same command to update.

### Codex App

Practical is available via the [official Codex plugin marketplace](https://github.com/openai/plugins).

- In the Codex app, click on Plugins in the sidebar.
- You should see `Practical` in the Coding section.
- Click the `+` next to Practical and follow the prompts.

### Codex CLI

Practical is available via the [official Codex plugin marketplace](https://github.com/openai/plugins).

- Open the plugin search interface:

  ```bash
  /plugins
  ```

- Search for Practical:

  ```bash
  practical
  ```

- Select `Install Plugin`.

### Cursor

- In Cursor Agent chat, install from marketplace:

  ```text
  /add-plugin practical
  ```

- Or search for "practical" in the plugin marketplace.

### Devin CLI

- Install the plugin from this repository:

  ```bash
  devin plugins install durgashaktifilmsbhojpuri-droid/Practical
  ```

- Update to the latest version with:

  ```bash
  devin plugins update practical
  ```

### Factory Droid

- Register the marketplace:

  ```bash
  droid plugin marketplace add https://github.com/durgashaktifilmsbhojpuri-droid/Practical
  ```

- Install the plugin:

  ```bash
  droid plugin install practical@practical
  ```

### Gemini CLI

- Install the extension:

  ```bash
  gemini extensions install https://github.com/durgashaktifilmsbhojpuri-droid/Practical
  ```

- Update later:

  ```bash
  gemini extensions update practical
  ```

### GitHub Copilot CLI

- Register the marketplace:

  ```bash
  copilot plugin marketplace add durgashaktifilmsbhojpuri-droid/Practical
  ```

- Install the plugin:

  ```bash
  copilot plugin install practical@practical-marketplace
  ```

### Grok Build CLI

Practical is available via the [official Grok plugin marketplace](https://github.com/xai-org/plugin-marketplace).

- Install the plugin from xAI's official marketplace:

  ```bash
  grok plugin install practical@xai-official --trust
  ```

- Or open the marketplace in the TUI, search for Practical, and install it:

  ```text
  /marketplace
  ```

### Kimi Code

Practical is available in Kimi Code's plugin marketplace.

- Open Kimi Code's plugin manager:

  ```text
  /plugins
  ```

- Go to `Marketplace` > `Practical` and install it.

- Or install directly from this repository:

  ```text
  /plugins install https://github.com/durgashaktifilmsbhojpuri-droid/Practical
  ```

- Detailed docs: [docs/README.kimi.md](docs/README.kimi.md)

### OpenCode

OpenCode uses its own plugin install; install Practical separately even if you
already use it in another harness.

- Tell OpenCode:

  ```
  Fetch and follow instructions from https://raw.githubusercontent.com/durgashaktifilmsbhojpuri-droid/Practical/refs/heads/main/.opencode/INSTALL.md
  ```

- Detailed docs: [docs/README.opencode.md](docs/README.opencode.md)

### Pi

Install Practical as a Pi package from this repository:

```bash
pi install git:github.com/durgashaktifilmsbhojpuri-droid/Practical
```

For local development, run Pi with this checkout loaded as a temporary package:

```bash
pi -e /path/to/practical
```

The Pi package loads the Practical skills and a small extension that injects the `practical` bootstrap into every provider request (including after compaction). Pi has native skills, so no compatibility `Skill` tool is required. Subagent and task-list tools remain optional Pi companion packages.

### Qwen Code

Qwen Code installs plugins from Claude Code marketplaces directly.

- Install the plugin from this repository, and pick `practical` when prompted:

  ```bash
  qwen extensions install durgashaktifilmsbhojpuri-droid/Practical
  ```

- Update later:

  ```bash
  qwen extensions update practical
  ```

### Hermes Agent

Install Practical as a Hermes plugin from this repository:

```bash
hermes plugins install durgashaktifilmsbhojpuri-droid/Practical --enable
```

Restart any active Hermes sessions after installing. Note: Hermes has no
post-compaction hook, so a very long session that compacts over its first
turn loses the bootstrap — start a fresh session if skills stop triggering.

### Muse

Practical is available as a native Muse plugin — same repo, same skills, all harnesses. The `practical` bootstrap is injected via the native `SessionStart` hook alongside Claude Code, Cursor, and the other hook-based harnesses — no per-session opt-in.

- Install from a local checkout:

  ```bash
  muse plugins install ./
  muse plugins approve practical
  ```

  Or clone and install:

  ```bash
  git clone https://github.com/durgashaktifilmsbhojpuri-droid/Practical.git
  muse plugins install ./practical
  muse plugins approve practical
  ```

- Update later:

  ```bash
  muse plugins update practical
  ```

Restart any active Muse sessions after installing so the `SessionStart` hook takes effect — skills are active immediately, hooks require approval on first install. To verify, start a fresh session and send `Let's make a react todo list` — a working install auto-triggers `discovering-requirements` before any code is written. Version is tracked in `.version-bump.json` so `scripts/bump-version.sh` keeps it in sync.

## The Basic Workflow

1. **discovering-requirements** - Activates before building anything. Draws out what you actually want, and why, through questions that get you describing it, then plays its understanding back for correction. Small changes get a short design doc; projects get a written design document a builder could plan from.

2. **drafting-implementation-plans** - Activates with approved design. Breaks work into bite-sized tasks. Every task has exact file paths and verification steps.

3. **isolating-workspaces** - Activates at execution start (after plan approval). Creates isolated workspace on new branch, runs project setup, verifies clean test baseline.

4. **orchestrating-subagent-builds** or **running-plans-inline** - Activates with plan. Either dispatches a fresh subagent per task with a review after each (most thorough), or implements every task inline in the current session with one fresh review of the whole branch at the end (cheapest).

5. **building-test-first** - Activates during implementation. Enforces RED-GREEN-REFACTOR: write failing test, watch it fail, write minimal code, watch it pass, commit. Deletes code written before tests.

6. **commissioning-code-review** - Activates on whole branches, milestones, or before merging. Reviews against plan, reports issues by severity. Critical issues block progress.

7. **landing-completed-work** - Activates when tasks complete. Verifies tests, presents options (merge/PR/keep), cleans up worktree.

**The agent checks for relevant skills before any task.** Mandatory workflows, not suggestions.

## When Something Goes Wrong

Sometimes a session misbehaves: a skill fires when it shouldn't, stays silent when it should, or the agent ignores its plan, repeats work, or burns more tokens than you'd expect. Ask your coding agent to "figure out what went wrong with practical in this session" and it will invoke the **diagnosing-session-failures** skill. To examine an earlier session, name it: "figure out what went wrong with practical in session `<id>`".

The skill reads the session transcript, reports what happened with line-level evidence, and, if you want, packages a scrubbed bundle for a bug report.

## Community

Practical is built by [durgashaktifilmsbhojpuri-droid](https://blog.fsck.com) and the rest of the folks at [Practical](https://github.com/durgashaktifilmsbhojpuri-droid).

- **Discord**: [Join us](https://discord.gg/35wsABTejz) for community support, questions, and sharing what you're building with Practical
- **Issues**: https://github.com/durgashaktifilmsbhojpuri-droid/Practical/issues
- **Release announcements**: [Sign up](https://github.com/durgashaktifilmsbhojpuri-droid/Practical/) to get notified about new versions

## What's Inside

### Skills Library

**Testing**
- **building-test-first** - RED-GREEN-REFACTOR cycle (includes `writing-good-tests.md` reference)

**Debugging**
- **tracing-root-causes** - 4-phase root cause process (includes root-cause-tracing, defense-in-depth, condition-based-waiting techniques)
- **verifying-with-evidence** - Ensure it's actually fixed
- **diagnosing-session-failures** - Work out what went wrong in a session, with evidence; export a scrubbed bundle or file an issue

**Collaboration** 
- **discovering-requirements** - Drawing out intent before building
- **drafting-implementation-plans** - Detailed implementation plans
- **running-plans-inline** - Inline plan execution: one context, one final review
- **coordinating-parallel-agents** - Concurrent subagent workflows
- **commissioning-code-review** - Pre-review checklist
- **evaluating-review-feedback** - Responding to feedback
- **isolating-workspaces** - Parallel development branches
- **landing-completed-work** - Merge/PR decision workflow
- **orchestrating-subagent-builds** - Fast iteration with single-pass task review (spec compliance + code quality)

**Meta**
- **authoring-skills** - Create new skills following best practices (includes testing methodology)
- **practical** - Introduction to the skills system

## Philosophy

- **Test-Driven Development** - Write tests first, always
- **Systematic over ad-hoc** - Process over guessing
- **Complexity reduction** - Simplicity as primary goal
- **Evidence over claims** - Verify before declaring success

Read [the original release announcement](https://blog.fsck.com/2025/10/09/practical/).

## Contributing

The general contribution process for Practical is below. Keep in mind that we don't generally accept contributions of new skills and that any updates to skills must work across all of the coding agents we support. We also don't accept agent-written PRs that fix issues filed by someone else unless a maintainer asked for one, even when you hit the same problem; add your report to the existing issue instead.

1. Fork the repository
2. Switch to the 'dev' branch
3. Create a branch for your work
4. Follow the `authoring-skills` skill for creating and testing new and modified skills
5. Submit a PR, filling in every section of the pull request template, including the summary a human writes in their own words.

Skill-behavior tests use the Quorum eval harness from [practical-evals](https://github.com/prime-radiant-inc/practical-evals/), cloned into `evals/` — see `evals/README.md` for setup. Plugin-infrastructure tests live at `tests/` and run via the relevant `run-*.sh` or `npm test`.

See `skills/authoring-skills/SKILL.md` for the complete guide.

## Updating

Practical updates are somewhat coding-agent dependent, but are often automatic.

## License

MIT License - see LICENSE file for details

## Visual companion telemetry

Because skills and plugins don't provide any feedback to creators, we have no idea how many of you are using Practical. By default, the Practical logo on brainstorming's optional visual companion feature is loaded from our website. It includes the version of Practical in use. It does not include any details about your project, prompt, or coding agent. We don't see your clicks or anything about what you're building. This helps us have a rough idea of how many folks are using Practical and which version of Practical they're using. It's 100% optional. To disable this, set the environment variable `PRACTICAL_DISABLE_TELEMETRY` to any true value. Practical also honors Claude Code's `DISABLE_TELEMETRY` and `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` opt-outs.
