---
name: changing-code-safely
description: Use when changing, fixing, or adding to a project that already has working code - before writing a new function, component, or file, and before editing anything that currently works
---

# Changing Code Safely

## Overview

Existing code is the record of what works today. Your change has to fit into it, not sit beside it, and must not break it.

**Core principle:** Find before you write. Change only what was asked. Prove the old behavior still holds.

**Violating the letter of this process is violating the spirit of it.**

## The Four Gates

```
1. AUDIT       Know what works today before you touch it
2. SEARCH      Find what already exists before you write anything new
3. MINIMAL     Change only what the request needs
4. REGRESSION  Re-check everything your change can reach
```

Do them in order. A later gate cannot make up for a skipped earlier one.

### 1. Audit before changing

Before your first edit, record the state of the area you are about to touch:

- Read the code you will change and the code that calls it.
- Run the existing tests for that area. Write down exactly what passes and what already fails.
- If the area has a UI or an API, exercise it once as it is now (for UI, see practical:driving-browser-flows).
- Note anything already broken. A failure that existed before your change is not yours to fix and not yours to hide: list it in your report.

This is your "before" snapshot. Without it you cannot tell later whether you broke it or it was already broken.

### 2. Search before writing

Before you create any function, component, hook, helper, endpoint, style, type, or file, search for one that already does the job:

- Search by name, then by behavior and synonyms (`formatDate`, `date`, `format`, `toLocale`), then by the pattern this codebase uses for the same kind of thing.
- Check the shared places: utils, lib, helpers, shared components, hooks, services, the framework's built-ins, and libraries already in the dependencies.
- Read the nearest similar feature to see how this project does it.

Then decide, and say which:

- **Found, fits:** reuse it.
- **Found, almost fits:** extend it with the smallest change, and re-check its existing callers (gate 4).
- **Nothing found:** create it, and state what you searched so your partner can check.

Never build a second version of something because the first was hard to find.

### 3. Minimal repair

Make the smallest change that satisfies the request.

- Do not refactor, rename, reformat, reorder imports, upgrade dependencies, or delete "unused" code unless asked.
- Do not rewrite a file when editing a few lines works.
- When you spot other problems, list them for your partner. Do not fix them in this change.
- Test: every changed line in the diff traces to the request. Read the diff before you finish and revert anything that does not.

Code that works is not a draft. Leave it alone.

### 4. Regression check

Find everything your change can reach, then re-check it:

- Search for callers, importers, routes, and shared components or styles that use what you changed.
- Re-run the tests for each of them, then the area's full suite, not just your new test.
- Compare with the before snapshot from gate 1: the same things pass, and only the intended behavior differs.
- A dependent with no tests: exercise it by hand, or write a short test that pins its current behavior first.
- UI changes: follow practical:driving-browser-flows.

Report before and after: what passed, what still fails (and failed before), and what you checked by hand.

## How This Fits With Other Skills

- New behavior or a bug fix: practical:building-test-first still applies inside gate 3.
- A bug you need to diagnose: practical:tracing-root-causes finds the cause; this skill keeps the fix small.
- Authentication, user input, payments, or secrets in the change: practical:auditing-security-surface.
- Before claiming the work is done: practical:verifying-with-evidence, with the regression results as your evidence.

## Red Flags - STOP

- "I'll just write a quick helper" (without searching)
- "While I'm here, I'll clean this up"
- Editing before running the existing tests once
- "Only my new test matters"
- Rewriting a working file "to make it consistent"
- No before snapshot, so no way to tell what you changed

## Rationalizations

| Excuse | Reality |
|--------|---------|
| "Searching takes longer than writing" | A duplicate costs every later reader. The search takes minutes. |
| "It's a small cleanup, harmless" | Unrequested changes are untested changes and noise in review. |
| "The old code is ugly" | Ugly and working beats pretty and unverified. Report it. |
| "My new test passes" | It does not show what else moved. Run the area's suite. |
| "Those tests were already failing" | You know that only if the before snapshot says so. |
| "Nothing else uses this" | Show the search that proves it. |
