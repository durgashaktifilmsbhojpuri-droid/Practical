---
name: auditing-security-surface
description: Use when a change touches authentication, authorization, user input, API endpoints, sessions, file uploads, payments, or secrets and credentials, or before merging code that handles any of these
---

# Auditing Security Surface

## Overview

Happy-path tests only prove the right user can do the right thing. Security bugs live in what the wrong user, or an attacker, can do. Check that side on purpose.

**Core principle:** Test as the wrong user. Evidence before "secure".

**Violating the letter of this process is violating the spirit of it.**

## The Iron Law

```
NO "THIS IS SECURE" CLAIM - ONLY "I CHECKED THESE THINGS AND FOUND THESE RESULTS"
```

This is a focused checklist, not a full audit or penetration test. Say what you checked and what you did not.

## Scope

Test only the project you are working on, in a local or staging environment. Never probe production or systems you do not own. Fixing in the code you changed is in scope; a large flaw elsewhere gets reported, not silently rewritten. A security-sensitive action you cannot undo (rotating a live key, changing production access) is your partner's call: stop and ask.

## The Checks

Run the groups that match the change. Each item is checked by running something, not by reading and assuming.

### 1. Authentication

- Passwords are stored hashed with a slow algorithm (bcrypt, argon2, scrypt), never plain or fast-hashed.
- Login, reset, and signup resist guessing: rate limit or lockout exists.
- Session tokens or JWTs expire, are verified (signature and expiry) on the server, and logout actually invalidates them.
- Session cookies set `HttpOnly`, `Secure`, and `SameSite`.
- Reset links and tokens are single-use, expire, and are not guessable.

### 2. Authorization

- Every endpoint and action checks permission on the server. Hiding a button is not protection.
- **Test with three callers:** no login, user A, and user B. Request user B's records as user A by changing the id (IDOR). Call admin-only actions as an ordinary user. Each must be refused.
- The server decides ownership and role from the session, not from a field the client sends.

### 3. API and input

- All input is validated on the server: type, length, range.
- Database access uses parameterized queries, not string building.
- User text shown on a page is escaped (XSS). Rich HTML is sanitized.
- State-changing requests on cookie sessions have CSRF protection.
- Uploads check type and size, and are not stored where they can run.
- Requests cannot set fields they should not (mass assignment, for example `role: "admin"`).
- CORS is not `*` for authenticated APIs. Error responses do not leak stack traces, queries, or internal paths.

### 4. Secrets

- No keys, tokens, passwords, or connection strings in source, config checked into git, logs, or client bundles. Search the diff and the repo:

```bash
git diff --cached | grep -inE "(api[_-]?key|secret|token|passw(or)?d|private[_-]?key|BEGIN [A-Z ]*PRIVATE KEY)"
git ls-files | grep -iE "(^|/)\.env"
```

- `.env` and key files are in `.gitignore`; only a placeholder example file is committed.
- A secret that reached git is compromised: it must be rotated. Deleting the line does not fix it. Tell your partner.

### 5. Payments and dependencies

- The server computes prices and totals. A total sent by the client is never trusted.
- Payment webhooks verify the provider's signature.
- New dependencies are needed and maintained; run the project's audit (`npm audit`, `pip-audit`, or the equivalent) when one exists.
- Debug mode and verbose errors are off outside local development.

## Reporting

For each finding give: severity (high, medium, low), file and line, how you reproduced it, and the smallest fix. End with two lists: **Checked** and **Not checked**. Both are required.

## Red Flags - STOP

- "It's internal, nobody will attack it"
- "The frontend already prevents that"
- "Nothing sensitive here" (without looking at what the data is)
- Calling it secure after reading code only
- Testing authorization only as the logged-in owner
- Pasting a real secret into code "just for now"

## Rationalizations

| Excuse | Reality |
|--------|---------|
| "The UI hides it from normal users" | Attackers do not use your UI. Call the API directly. |
| "We validate on the client" | Client checks are a convenience. The server decides. |
| "It's just a small endpoint" | Small endpoints expose whole tables. |
| "I'll remove the key before merge" | It is already in history. Rotate it. |
| "Tests pass, so it's safe" | Tests rarely run as the wrong user. Do it yourself. |
| "Everyone uses this library, it's fine" | Check how you configured it and whether it has known issues. |

## Related Skills

- practical:changing-code-safely: keeps the fix small and re-checks what your change reaches.
- practical:driving-browser-flows: exercises login, session, and checkout as a real user would.
- practical:verifying-with-evidence: the Checked and Not-checked lists are your evidence.
