# User Inyerface Test Cases

Source: userinyerface-test-cases MCP server (`list_test_cases`, `get_test_case`).

## Index

| ID | Title |
| --- | --- |
| TC1 | Registration - Card 1 Password Policy Compliance |
| TC2 | Registration - Card 1 Email Domain Extensions |
| TC3 | Cookies Consent - Dismiss Cookies Banner |
| TC4 | Game Session - Timer Start and Increment |

## TC1 — Registration - Card 1 Password Policy Compliance

- **Epic:** User Inyerface Registration
- **Feature:** Card 1 - Credentials
- **Story:** Password policy
- **Severity:** critical
- **Host:** https://userinyerface.com/game.html
- **Preconditions:** Game page is opened in a fresh browser session; Card 1 is displayed (page indicator shows '1 / 4')

### Test data

| Field | Value |
| --- | --- |
| password | ZXCVB12345 |
| email_name | aqauser |
| email_domain | example |
| email_extension | .com |

### Steps

| Step | Action | Expected result |
| --- | --- | --- |
| 1 | Enter the password from test data. Password policy: at least 10 characters, at least 1 uppercase letter, at least 1 numeral | Password field contains the entered value |
| 2 | Enter email name and email domain from test data, select the email extension from the dropdown | Email name and domain fields are populated; selected extension is displayed in the dropdown |
| 3 | Accept Terms & Conditions by unchecking the 'I do not accept the Terms & Conditions' checkbox (checked by default) | Checkbox is unchecked; no Terms & Conditions error is displayed |
| 4 | Click the 'Next' link | Card 2 (avatar and interests) is opened; page indicator shows '2 / 4' |

## TC2 — Registration - Card 1 Email Domain Extensions

- **Epic:** User Inyerface Registration
- **Feature:** Card 1 - Credentials
- **Story:** Email domain extension
- **Severity:** normal
- **Host:** https://userinyerface.com/game.html
- **Preconditions:** Game page is opened in a fresh browser session; Card 1 is displayed (page indicator shows '1 / 4')

### Test data

| Field | Value |
| --- | --- |
| password | Aqauser12345 |
| email_name | aqauser |
| email_domain | example |
| email_extensions | .org, .co.uk, .net, .gov, .de, .fr, .nl, .com, .be, .jpg |

### Steps

| Step | Action | Expected result |
| --- | --- | --- |
| 1 | Enter the password, email name and email domain from test data | Password, email name and domain fields are populated |
| 2 | Select the current email extension from the test data list in the dropdown | Selected extension is displayed in the dropdown |
| 3 | Accept Terms & Conditions by unchecking the 'I do not accept the Terms & Conditions' checkbox (checked by default) | Checkbox is unchecked; no Terms & Conditions error is displayed |
| 4 | Click the 'Next' link | Card 2 is opened; page indicator shows '2 / 4' |
| 5 | Reload the game page and repeat steps 1-4 for every remaining extension in the test data list | Each of the 10 email extensions is accepted and Card 2 is opened every time |

## TC3 — Cookies Consent - Dismiss Cookies Banner

- **Epic:** User Inyerface Legal
- **Feature:** Cookies Policy
- **Story:** Dismiss cookies banner
- **Severity:** normal
- **Host:** https://userinyerface.com/game.html
- **Preconditions:** Game page is opened in a fresh browser session

### Steps

| Step | Action | Expected result |
| --- | --- | --- |
| 1 | Wait for the cookies banner to appear at the top of the page | Banner 'This site uses cookies, is that a problem for you?' is displayed shortly after page load with 'Not really, no' and 'Yes' buttons |
| 2 | Click the 'Not really, no' button | Cookies banner is closed and no longer displayed on the page |

## TC4 — Game Session - Timer Start and Increment

- **Epic:** User Inyerface Game Flow
- **Feature:** Session Timer
- **Story:** Timer initialization
- **Severity:** critical
- **Host:** https://userinyerface.com/game.html
- **Preconditions:** Browser session is started; game page is not opened yet

### Steps

| Step | Action | Expected result |
| --- | --- | --- |
| 1 | Open the game page | Timer is displayed in the page header and starts from 00:00:00 (format HH:MM:SS) |
| 2 | Observe the timer value for several seconds | Timer value increases by 1 second every second |
