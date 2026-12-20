---
name: driving-browser-flows
description: Use when a change affects what users see or click - buttons, forms, navigation, login, or checkout flows - and unit tests alone cannot show that the screen actually works
---

# Driving Browser Flows

## Overview

A component that renders in a unit test can still have a dead button, a form that never submits, or a checkout that charges twice. Only a real browser driving the real app shows what a user gets.

**Core principle:** Do what the user does, in a real browser, and look at what happens.

**Violating the letter of this process is violating the spirit of it.**

## The Iron Law

```
NO "THE UI WORKS" CLAIM WITHOUT HAVING USED IT IN A REAL BROWSER
```

If you could not run a browser, say "not verified in a browser". Never say it works.

## Setup

1. **Find the tool.** Use what the project already has: Playwright or Cypress config, an e2e folder, a browser tool in your harness. If none exists, installing Playwright is a reasonable default; tell your partner you are adding it.
2. **Start the real app** (dev server or a local build) and note the URL.
3. **Use safe data.** Local or staging environment, test accounts, payment sandbox or test mode. Never production, never a real card, never real customers' data or emails. If only production exists, stop and ask.

## The Process

1. **List the flows** your change touches, plus the critical flows next to it (the page's main action, login, anything sharing the changed component).
2. **Act like a user.** Click the real buttons, type into the real fields, press submit, follow the links. Do not set state, call the API directly, or navigate straight to the end page to skip a step.
3. **Check four things after each action:**
   - The screen shows the right result.
   - The network call returned the expected status, with no failed requests.
   - The console has no new errors.
   - After a page reload, the data is still there (it was saved, not just displayed).
4. **Try the unhappy paths:** empty required fields, invalid input, double-click on submit, browser back, a server error, an expired session.
5. **Check the viewport** at phone width when you changed layout or navigation.
6. **Keep the evidence:** test output, screenshots, or the exact steps and what you saw.

When the project has e2e tests, add or update one for the flow you checked so the check repeats.

## Checkout and Payment Flows

Walk the whole path in test mode: cart, quantity change, address, shipping, payment, confirmation.

- Totals, tax, shipping, and discounts add up on every step.
- Double-clicking "Pay" creates one order and one charge.
- A declined test card shows an error and keeps the cart.
- After confirmation, the order exists (check the order page or the database) and the confirmation matches it.
- Going back and refreshing mid-checkout does not lose or duplicate anything.

## What Does Not Count

| Claim | Not sufficient |
|-------|----------------|
| "The form works" | The component renders in a unit test |
| "Checkout works" | The API endpoint returns 200 in curl |
| "The button works" | The click handler is wired in the code |
| "Login works" | You set the session cookie by hand |
| "No errors" | You did not open the console |

## Red Flags - STOP

- "The code looks right, the UI should work"
- Skipping straight to the confirmation page
- Testing only the happy path
- Marking it verified after a screenshot of the first screen
- Running against production because it is easier
- "Browser testing is slow, the unit tests cover it"

## Rationalizations

| Excuse | Reality |
|--------|---------|
| "Unit tests pass, so the screen works" | Unit tests do not load the page, the network, or the browser. |
| "It's a small CSS change" | CSS breaks layout and hides buttons. Look at the page. |
| "I can't open a browser here" | Then report it as not verified. Do not guess. |
| "The checkout is too risky to click through" | Test mode makes it safe. If there is no test mode, ask first. |
| "I'll test it after the PR" | The claim comes before the PR. See practical:verifying-with-evidence. |

## Related Skills

- practical:changing-code-safely: the regression gate points here for UI changes.
- practical:verifying-with-evidence: browser results are the evidence for any "the UI works" claim.
- practical:auditing-security-surface: login, session, and payment flows get a security check as well.
