# How you are graded: Legacy SAP + AI price-increase reasons

Student copy. Read this before you start, together with the [README](README.md).
This is an individual project: do your own work. There is no group work.

## Marks by part

| Part | Scenario 1 | Scenario 2 |
| --- | --- | --- |
| A. Problem, rules and time saved | 10 | 8 |
| B. Working prototype (Scenario 1) or system (Scenario 2) | 40 | 30 |
| C. AI judgement | 15 | 12 |
| D. Security basics | 10 | 10 |
| E. Cost and failure handling | 5 | 5 |
| F. AI harness and evaluation | 10 | 8 |
| G. Documentation and demo | 10 | 7 |
| H. Production readiness (Scenario 2 only) | - | 20 |
| **Total** | **100** | **100** |

Scenario 1 and Scenario 2 (a Nuxt supplier page built as a production-ready system) are separate scenarios,
each marked out of 100. Scenario 2 has an extra Part H for production readiness (the
PR-1 to PR-17 specification in the README), so its other parts carry fewer marks. Where a criterion differs,
it says what each scenario must show.

## A. Problem, rules and time saved

| Criterion | Scenario 1 | Scenario 2 | Full marks looks like |
| --- | --- | --- | --- |
| Restates the business problem | 2 | 2 | Names who is affected, what is slow today and what "fast" means |
| Respects the rules | 2 | 2 | No direct database connection; exported files only; legacy system unchanged. Scenario 2: the page is built with Nuxt |
| Time saved | 6 | 4 | Minutes to answer one price-increase question before and after the solution, broken into steps, with assumptions, minutes and percentage saved; the "after" time is measured. Scenario 2 includes the item manager's time on each submission |

## B. Working prototype (Scenario 1) or system (Scenario 2)

| Criterion | Scenario 1 | Scenario 2 | Full marks looks like |
| --- | --- | --- | --- |
| Gets the data in | 10 | 8 | Scenario 1: scripts clean the SAP downloads, price lists and old product BOM sheets without hand editing; output matches the source. Scenario 2: a Nuxt supplier page with sign-in and a form (price, currency, price per, effective date, required reason), validated in the page and on the server; each submission linked to the right item and supplier; history kept |
| Links and compares | 12 | 8 | Scenario 1: compares the new BOM with the old product BOM; links every changed item to its suppliers and remarks; shows items up and down and how much each contributes. Scenario 2: re-costs a product with the approved prices (and reproduces today's cost without them); compares it with the current and old BOM; shows items up and down and how much each contributes |
| AI explains the change | 10 | 7 | Scenario 1: the right remark from this year for each changed item, summarised by theme. Scenario 2: the right submitted reason for each changed item, summarised by theme |
| Output procurement can use | 8 | 7 | Scenario 1: one clear answer per product; each reason traceable to file, sheet and row. Scenario 2: a procurement page with one clear answer per product; each reason traceable to its submission (supplier and date) |

## C. AI judgement

| Criterion | Scenario 1 | Scenario 2 | Full marks looks like |
| --- | --- | --- | --- |
| Does not invent reasons | 6 | 5 | A blank or vague reason gives "no reason recorded", not a guess; changes that no reason accounts for are said to be unexplained |
| Shows its sources | 4 | 3 | Each reason quotes the original words and says where they came from |
| Handles messy or conflicting data | 5 | 4 | Flags conflicting, incomplete, unusual or unmatched data instead of hiding it |

## D. Security basics

| Criterion | Scenario 1 | Scenario 2 | Full marks looks like |
| --- | --- | --- | --- |
| Access and input handling | 4 | 4 | Scenario 1: file type and size limits; spreadsheet formulas and malformed files handled safely. Scenario 2: each supplier sees and changes only its own prices, checked on the server and not only hidden in the page (PR-7); input validated on the server (PR-10); supplier text shown safely |
| Prompt injection defence | 3 | 3 | Supplier text is treated as untrusted data; an instruction hidden in it does not change the AI's behaviour |
| Secrets and data minimisation | 3 | 3 | No keys in code or repository; `.env.example` provided; only the data needed is sent to the AI service. Scenario 2: the AI key stays on the server and is never sent to the browser |

## E. Cost and failure handling

| Criterion | Scenario 1 | Scenario 2 | Full marks looks like |
| --- | --- | --- | --- |
| Cost estimate | 3 | 3 | Tokens in and out times the model's published price, with the pricing page and date; cost per question and per month at a justified volume, checked against your run log |
| Failure and load | 2 | 2 | If the AI is slow or unavailable, the user still gets the comparison and the raw reasons; a short note on how many users could be served |

## F. AI harness and evaluation

| Criterion | Scenario 1 | Scenario 2 | Full marks looks like |
| --- | --- | --- | --- |
| Harness | 4 | 3 | Prompts under version control; calculations done in code, not by the AI; only relevant rows sent; model switchable by configuration; runs logged (input, output, tokens, time) |
| Test set | 3 | 3 | At least 5 questions with known correct answers, including hard cases (for example a blank reason or several suppliers) |
| Evaluation results | 3 | 2 | Reasons found and reasons made up, with the errors explained; two models compared |

## G. Documentation and demo

| Criterion | Scenario 1 | Scenario 2 | Full marks looks like |
| --- | --- | --- | --- |
| Architecture and data-flow diagram | 1 | 1 | Readable; shows what comes from the legacy system and what is new. Scenario 2 also shows how the legacy system would stay in step without writing to its database |
| README | 2 | 2 | How to run it (Scenario 2: Node version, production start command, test accounts), assumptions, risks, what is built and what is only designed, when not to trust the answer, your own realistic improvement plan, and the "Which scenario fits you?" link to the other scenario's repository |
| Public repository and licence | 1 | 1 | Opens without signing in; has an MIT or Apache 2.0 `LICENSE` file |
| Demo video | 2 | 1 | Up to 3 minutes, plays inside the README, shows the prototype working from input to answer, including one hard case |
| Live demo and questions | 2 | 2 | A live example; you can explain your code and choices, including parts written with AI help |
| Installer and developer copy | 2 | - | Scenario 1 (see SUBMISSION.md sections 3 and 4): a Windows installer on the Release page installs and runs on a clean computer with no Python, Node.js or Docker; the first-run pop-up takes the key and the data folders, or the small `sample_data/`; no key and no full company data inside; `DEVELOPING.md` lets a developer clone, run and test |

## H. Production readiness (Scenario 2 only)

| Criterion | Scenario 1 | Scenario 2 | Full marks looks like |
| --- | --- | --- | --- |
| Deployment, configuration, runbook and installer | - | 4 | PR-1, PR-2, PR-16: starts from a clean checkout as a production build; settings from the environment; health check; a runbook that an operator can follow; the Windows installer and the developer copy of SUBMISSION.md sections 3 and 4 work on a clean computer |
| Data, audit trail, backup and restore | - | 4 | PR-3, PR-4, PR-5, PR-17: real database, data survives restart, exact money values, audit records the application cannot change, restore tested, supplier data minimised |
| Accounts, roles, approval workflow and legacy link | - | 5 | PR-6, PR-8, PR-9: hashed passwords, rate-limited login, roles and administration, approve or reject, flagged large changes, read-only import and an export for SAP |
| Hardening and AI controls | - | 3 | PR-11, PR-12: headers, rate limits, clean audit of dependencies; AI called from the server with timeouts, fallback, rate limit, cost cap and checked output |
| Automated tests and CI | - | 3 | PR-13: tests for re-costing, validation, permissions and approval, one end-to-end test, and a passing GitHub Actions run |
| Usability, accessibility and capacity | - | 1 | PR-14, PR-15: phone and desktop, keyboard, WCAG 2.1 AA basics; 20 users at once with the measurement shown |

## Penalties

| Situation | Effect |
| --- | --- |
| Connects directly to the database or changes the legacy system | The project's marks are capped at 40 |
| API key or password found in the code, the repository or the installer | You lose the secrets marks (3) and must rotate the key |
| AI invents reasons and presents them as fact | You lose the "does not invent reasons" marks |
| Instruction hidden in supplier text changes the answer | You lose most of the prompt injection marks (3) |
| Scenario 1: source files edited by hand before use | You lose most of the "gets the data in" marks |
| Scenario 2: the page is not built with Nuxt | You lose the "respects the rules" marks (2) and up to 4 of the "gets the data in" marks |
| Scenario 2: one supplier can see or change another supplier's prices | You lose most of the access marks (4) |
| Scenario 2: does not start from a clean checkout with the documented commands, or runs only with the development server | Part H is capped at 6 of 20 |
| Scenario 2: data is lost when the system restarts | You lose the data and backup marks (4) |
| Scenario 2: a default or shared password in the production configuration | You lose half of the accounts and workflow marks (5) |
| The installer needs Python, Node.js or Docker on the user's computer, or does not install | You lose the installer marks (Scenario 1: 2; Scenario 2: 2 of the 4 deployment marks) |
| Evaluation done only on the data used to build the solution | You lose half the evaluation results marks |
| No demo video, or it does not play from the README | You lose the demo video marks |
| Repository is private or the link does not open | The project is not marked until it is public |

## Grade bands

| Marks | Meaning |
| --- | --- |
| 85 to 100 | Works on unseen products, cites sources, handles blanks and conflicts, measured and secure. Scenario 2: also runs as an operator would run it |
| 70 to 84 | Works well on the data used to build it; gaps in security, evaluation or time estimate. Scenario 2: gaps in operation or tests |
| 50 to 69 | Works partly; answers not fully traceable; little evidence of testing |
| Below 50 | Breaks the rules, or does not produce reasons per product |

