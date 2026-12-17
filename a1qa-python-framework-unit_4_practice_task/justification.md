# Unit 4: Diagnostics & Test Coverage Justification

**Student Name:** Ana Gulishvili  
**Stack:** Python  
**Repository:** [AnaGulishvili123/practice-repository · Unit 4](https://github.com/AnaGulishvili123/practice-repository/tree/task/unit_4_practice/a1qa-python-framework-unit_4_practice_task)

## Part 1. Suite execution triage

| Test | Observed over 10 runs | Status in the Allure report | Root cause category | Evidence (run, step, screenshot) | Action taken or proposed |
| :--- | :--- | :--- | :--- | :--- | :--- |
| TC1 | 10/10 failed on an assertion | Failed | Suspected product defect — password policy mismatch | Run 1, “Verify that the second registration card is displayed”. After 10.014 s, the screenshot still showed Card 1. The page source lists an extra email-letter rule. See `evidence/TC1_failed.png`. | Report the mismatch. The supplied password meets all three documented rules. Isolate the rule blocking submission by varying one input at a time. Keep TC1 unchanged. |
| TC2 | 10/10 passed | Passed | Testing pyramid anti-pattern | Run 1, “Registration – Card 1 Email Domain Extensions”, 3.728 s in the Allure Suites view. The loop repeats the full registration flow for each extension. | Keep TC2 unchanged for this exercise. Move repeated checks to lower layers as described in Part 2. |
| TC3 | 10/10 timed out | Broken | Test defect — incorrect locator | Run 1, “Click the 'Not really, no' button”. The banner was visible, but Playwright waited 10 seconds for the exact name `Not really,no`. See `evidence/TC3_broken.png`. | Propose adding the missing space after the comma in the page object. Increasing the timeout would still leave the locator unmatched. Keep TC3 unchanged. |
| TC4 | 9 failures in 9 visible runs. Run 10 was outside the capture. | Failed in runs 1–9 | Race condition — timing-dependent assertion | Run 1, “Verify that the timer starts at 00:00:00”. The read step took 858 ms, including an 825 ms pause. The assertion, screenshot and page source all showed `00:00:01`. See `evidence/TC4_failed.png`. | Remove the fixed pause and use Playwright’s retrying `expect()` on the timer locator. As a follow-up, control the browser clock to verify the initial value and subsequent ticks reliably. |

Run 1 contains two entries for each test with identical statuses. I counted each test once per numbered run. The timer can advance before the assertion runs. Once it reaches one second, retrying the zero check cannot recover the missed initial value. The available baseline results show repeated failures, so a change between passing and failing remains unconfirmed.

## Part 2. Testing pyramid (TC2)

TC2 repeats the same browser flow for ten email extensions.

1. **Why can a passing test like this still be an anti-pattern, even though it matches the specification?**

   Only the email extension changes. For each value, the browser opens the page, fills the same fields, accepts the terms and submits the form. That repeats expensive work and exposes every case to page-loading delays. If the third extension fails, the loop stops and the remaining seven go untested.

2. **How would you distribute its checks across the testing pyramid to keep 100% requirements coverage and reduce execution time?**

   - **Unit / component layer.** Run an independent case for each of the ten allowed values — `.org`, `.co.uk`, `.net`, `.gov`, `.de`, `.fr`, `.nl`, `.com`, `.be` and `.jpg`. Verify that the dropdown displays the selected value, the form builds the correct address and valid input advances the component to Card 2. This keeps failures isolated. The specification explicitly accepts `.jpg`.
   - **API layer.** If an endpoint validates registration data, submit all ten addresses and verify the response for each. Test missing or unsupported extensions against documented error rules. If validation occurs entirely in the browser, cover these rules at the component layer.
   - **UI layer.** Keep two checks in the fast suite. One positive case selects `.co.uk`, submits valid data and verifies Card 2 and `2 / 4`. One negative case leaves the required password empty and checks the validation message and `1 / 4`. The negative case adds coverage beyond TC2. Step 5 explicitly requires reloading and reaching Card 2 for all ten extensions. Retain that full UI sequence in scheduled regression to preserve the literal requirement while shortening routine runs.

## Part 3. Requirements coverage

I compared the MCP test cases with the original test methods. Performing an action alone does not verify its expected result.

### TC1 — Password policy compliance

- **Step 1 — Partial.** The test enters `ZXCVB12345`. Add a value assertion to confirm the field contains the full password.
- **Step 2 — Partial.** The test fills the email and selects an extension. Assert that the fields contain `aqauser` and `example` and the dropdown displays `.com`.
- **Step 3 — Partial.** The helper accepts the terms. Verify that the refusal checkbox starts checked, becomes unchecked and leaves no terms error.
- **Step 4 — Implemented, failing.** The test clicks Next and checks the interests title and `2 / 4`. The title assertion fails first, so the indicator check is never reached. Add an explicit avatar control check to verify both parts of Card 2.

### TC2 — Email domain extensions

- **Steps 1–3 — Partial.** For each case, assert the password, email name and domain values, the displayed extension, the initial and final checkbox states and the absence of a terms error.
- **Step 4 — Covered.** The test clicks Next and checks the interests title and `2 / 4`.
- **Step 5 — Partial.** The test opens the game URL for every fixture value and checks `1 / 4`. It does not independently verify that the fixture contains all ten specified extensions. Check the set and count against the MCP list, verify a fresh form after each reload and report each extension independently.

### TC3 — Dismiss cookies banner

- **Step 1 — Partial.** The test waits for the banner and checks that it is open. Add checks for its position at the top, the exact message “This site uses cookies, is that a problem for you?” and both buttons, “Not really, no” and “Yes”. Agree on a measurable limit for “shortly after page load”.
- **Step 2 — Blocked.** The click times out before the dismissal assertion runs. Correct the locator in a separate change and use a retrying visibility assertion to confirm that the banner disappears.

### TC4 — Timer start and increment

- **Step 1 — Partial.** The original test reads the timer once after a fixed delay. Check that the header timer is visible and shows `00:00:00` in the required format before the first tick.
- **Step 2 — Missing.** The original test never reads a second value. With a controlled clock, verify that the timer stays at zero through 999 ms, advances to `00:00:01` at 1,000 ms and reaches `00:00:02` at 2,000 ms. Checking consecutive values alone does not establish the one-second interval.
