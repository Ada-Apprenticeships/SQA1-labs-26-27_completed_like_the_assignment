# SQA1 Marked Exemplar: Zara

**Application:** Ada Events bookings (the labs repository.

**Marked against:** The Assignment 1 rubric

**Mark:** 74 (71–85 band)

- **It is not perfect.** The feedback says what held the mark back.

## Marks

| **Criterion**                                | **Weight** | **Mark** | **Weighted**              |
|----------------------------------------------|------------|----------|---------------------------|
| Inspection, Completion and Defect Resolution | 25%        | 74       | 18.50                     |
| Testing                                      | 30%        | 76       | 22.80                     |
| Security Assurance                           | 15%        | 75       | 11.25                     |
| Code Quality and Measurement                 | 15%        | 75       | 11.25                     |
| CI/CD and Git Practices                      | 15%        | 70       | 10.50                     |
| **Overall**                                  |            |          | **74.30, reported as 74** |

## Overall feedback

A clear, well-organised submission with strong evidence throughout. Your Git history tells the story of the work: almost every fix is preceded by a failing test, and each pull request links to its issue and records whether AI was used. Your critique of the AI-generated tests is excellent, because you measured it (6 of 16 mutants killed, then 16 of 16) rather than just describing it. Your interpretation of the measures is thoughtful, particularly your explanation of why complexity went up.

To reach the higher bands: look beyond the defects you were expecting. The note field is limited to 200 characters only in the browser, and the server accepts any length, which is an input validation defect you did not find. Set your quality gate up before you start fixing, so every change is checked by it, and keep each pull request to one issue.

## Feedback by criterion

### Inspection, Completion and Defect Resolution: 74

**What went well**

- A systematic inspection against R1 to R7 and a checklist, with every suspicion confirmed before it was logged. Your issues are consistent and complete: steps, expected and actual results, severity, ISO/IEC 25010 characteristic and requirement.

- Every requirement defect is fixed and verified, and the feature works for typical and edge cases, including the ones that are hard to see in the browser (#7, #8).

- Using the tools as well as inspection found a defect you had missed (#9), and you said so honestly.

**What would improve it**

- **Look beyond the expected defects.** The note field has `maxlength="200"` in the form, but nothing on the server checks its length, and SQLite does not enforce `String(200)`. Anyone can send a longer note. Finding defects like this, that nobody pointed you towards, is what the 86–100 band describes.

- Your prioritisation is stated in one sentence. Explain it more fully, using severity and likelihood: why was SQL injection more urgent than overbooking, for example?

- You mention simultaneous bookings as a risk in your release recommendation, but you did not log it as an issue. A risk you know about belongs in your issues list, even if you defer it.

### Testing: 76

**What went well**

- Test-first throughout: the history shows a failing test before each fix, so your tests are proven to detect the defects they cover.

- Good boundary testing, for example the parametrised capacity test that books exactly the last place and then one too many.

- Strong evidence that your tests find faults: mutation testing kills all 16 mutants of the booking rules, and you explain why coverage alone (87% on the draft) said little.

- An excellent, measured critique of AI-generated tests, naming a wrong test, weak assertions, and what you kept.

**What would improve it**

- #8 was fixed by the refactoring without a failing test first. Even when a refactoring fixes a defect, add the test first.

- Mutation testing only covers the booking rules. Say what is not mutation tested (the routes) and how else you know those tests are effective.

- No analysis of untested code: `cli.py` is at 38% coverage. It may not matter, but say so and why.

### Security Assurance: 75

**What went well**

- All three security flaws are demonstrated with failing tests, fixed with recognised techniques (ORM queries with bound parameters, an ownership check returning 403, output escaping), and protected by tests that would catch a regression.

- Bandit and pip-audit run in your pipeline, and you removed the unused vulnerable dependency rather than upgrading it, with a clear reason.

- You noted that Bandit did not find the broken authorisation (#7), which shows you understand what the tools can and cannot do.

**What would improve it**

- The note length gap (see Inspection) is also an input validation issue.

- You make setting `SECRET_KEY` a condition of release, which is good, but you did not log or fix the development fallback in the code. A setting that is insecure by default should be an issue.

### Code Quality and Measurement: 75

**What went well**

- A justified refactoring: extracting the booking rules into plain functions made them testable and allowed mutation testing, and you explained why.

- Ruff lint and formatting applied, and enforced by the pipeline.

- A before-and-after table with real interpretation, especially your explanation that complexity rose because the code now does the checks the draft left out.

- A clear, professional release recommendation: a decision, a condition, evidence, residual risks and the limits of your evidence, in under 200 words.

**What would improve it**

- Your recommendation is “yes, with one condition” while accepting a known overbooking risk under load. That can be the right call, but weigh it more openly: how likely is it, and what would it cost if it happened?

- The maintainability index fell slightly (68.00 to 64.23). Say what that does and does not mean.

### CI/CD and Git Practices: 70

**What went well**

- A complete quality gate on every pull request: lint, format check, tests with an 85% coverage threshold, Bandit and pip-audit, made required by a ruleset.

- A pull request blocked by a failing check and passing once corrected, shown in your video.

- A branch per change, descriptive commit messages, “Fixes #n” throughout, and AI use recorded in every pull request.

**What would improve it**

- **Your gate arrived after all your fixes.** The pipeline was added on the Thursday, so none of your fixes were checked by it. In your assignment, set the gate up first.

- PR #14 fixes four issues in one pull request. One issue per pull request makes each fix easier to review and to trace.

## Zara's video, with marker's notes

### Introduction (0:00 to 0:25)

| **Time** | **On screen**           | **What Zara says**                                                                                                                                                                                                                                            | **Marker's note**                                       |
|----------|-------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------|
| 0:00     | README evidence summary | Hi, I'm Zara. I took the bookings feature from the Ada Events app to production quality. I'll go through inspection, testing, security, quality and my release recommendation, then my pipeline and Git history. The README summary has everything I'll show. | Short and clear, and points the viewer to the evidence. |

### 1. Inspection, Completion and Defect Resolution (0:25 to 3:30)

| **Time** | **On screen**                                                         | **What Zara says**                                                                                                                                                                                                                                                             | **Marker's note**                                 |
|----------|-----------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------|
| 0:25     | R1 to R7 beside bookings.py; the checklist                            | I checked bookings.py and the templates against each requirement, R1 to R7, then worked through a checklist: boundaries, input, authorisation, injection, consistency and errors. I didn't log anything until I'd reproduced it.                                               | Names the method, not just the result.            |
| 0:55     | Running app: bob books 4, carol books 1, event shows 5 of 4           | This is issue 1. The capacity check adds one, so an event with 4 places takes 5 bookings. I used two different users so I was only testing capacity, not the one-booking rule.                                                                                                 | Good: explains a decision about the test data.    |
| 1:25     | My bookings: filter with ' then ' OR 1=1 --                           | Issue 5 is the most serious. The filter builds SQL from what you type: an apostrophe crashes it, and this shows every user's bookings, with Cancel buttons.                                                                                                                    |                                                   |
| 1:50     | Issues list                                                           | These are my nine issues, all using my template. As well as those, there's duplicate bookings, past events, the places-left count, notes shown as HTML, cancelling other people's bookings, party sizes the server doesn't check, and a vulnerable dependency pip-audit found. |                                                   |
| 2:25     | Issue #7 and its test                                                | Some I couldn't see in the browser: you can only see your own Cancel buttons, so I found issue 7 by reading the code and proved it with a test.                                                                                                                                | Shows judgement about how to confirm a defect.    |
| 2:45     | Running app: booking a full event, a past event, twice, with 0 places | Here's the fixed feature. Each of these is rejected with a clear message now, and places left is right.                                                                                                                                                                        |                                                   |
| 3:10     | README: prioritisation                                                | I fixed overbooking first, as the worked example, then the security defects because they carry the most risk, then the rest.                                                                                                                                                   | Too brief: explain the risk reasoning more fully. |

### 2. Testing (3:30 to 7:30)

| **Time** | **On screen**                                                 | **What Zara says**                                                                                                                                                                                                                                                                                                                                                         | **Marker's note**                                            |
|----------|---------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------|
| 3:30     | tests/test_bookings.py: the draft's tests                     | The draft's tests only check status codes, so they'd pass with every defect still there. That's why the draft had 87% coverage and nine defects.                                                                                                                                                                                                                           | A key insight, stated early.                                 |
| 3:55     | The parametrised capacity test; git log showing test then fix | For every defect I wrote a test first and committed it failing. Here's the capacity test: it books the last place, which should work, then one too many, which shouldn't. Then the fix commit, and it passes.                                                                                                                                                              |                                                              |
| 4:40     | Terminal: uv run pytest --cov=app                             | Running the suite live: 38 tests, all passing, 90% coverage.                                                                                                                                                                                                                                                                                                               | Could say what the untested 10% is and why it is acceptable. |
| 5:00     | Terminal: rm -rf mutants, mutmut run, mutmut results          | Coverage only shows code ran. Mutation testing changes the code and checks a test fails. My tests kill all 16 mutants of the booking rules. I had to move the rules out of the route first, because mutmut can't mutate decorated functions.                                                                                                                               | Explains why, not just what.                                 |
| 5:50     | PR #17; the AI tests before and after                        | I asked Copilot for tests for the booking rules. They all passed, but only killed 6 of 16 mutants. Most checked “is not None” instead of the message. One said places left could be minus two, which treats an overbooked event as correct, so I removed it. One tested a text party size, which isn't a requirement. After I fixed them, they kill 16 of 16 on their own. | Excellent: the critique is measured, not just described.     |

### 3. Security Assurance (7:30 to 9:30)

| **Time** | **On screen**                                        | **What Zara says**                                                                                                                                           | **Marker's note**                        |
|----------|------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------|
| 7:30     | SQL injection test failing, then mine() with the ORM | I proved the SQL injection with a failing test, then rewrote the filter with the ORM, so what you type is always treated as data.                            |                                          |
| 8:00     | Ownership test; cancel() with the 403 check          | For cancelling, I check the booking belongs to the logged-in user and return 403 if not. Bandit didn't find this one: it's a logic flaw, not a code pattern. | Good point about the limits of the tool. |
| 8:30     | XSS test; event.html before and after                | Notes were marked safe in the template, so HTML ran in the organiser's browser. I removed that, and the test checks the note still shows, escaped.           |                                          |
| 9:00     | pip-audit before and after                           | pip-audit found known vulnerabilities in urllib3, which nothing imports, so I removed it. Bandit and pip-audit both run on every pull request.               |                                          |

### 4. Code Quality, Measurement and Release Recommendation (9:30 to 12:15)

| **Time** | **On screen**                      | **What Zara says**                                                                                                                                                                                                                                                                                                                        | **Marker's note**                                                                 |
|----------|------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------|
| 9:30     | booking_rules.py; radon output     | I extracted the booking rules into plain functions, so they can be tested and mutated on their own. Ruff now checks lint and formatting on every pull request.                                                                                                                                                                            |                                                                                   |
| 10:00    | QUALITY.md table                   | My measures. Lint and formatting went to zero, coverage only moved from 87 to 90, but the mutation score went from 6 to 16 out of 16, which is the real improvement. Complexity of book went up, from 4 to 7, because it now does the checks the draft left out, so the draft's better score partly reflected missing requirements.       | Real interpretation of the measures.                                              |
| 10:45    | QUALITY.md: release recommendation | Can we release on Monday? Yes, with one condition: the secret key must be set in production, because the code falls back to a development value. All nine defects are fixed with regression tests, and the gate blocks any change that breaks them.                                                                                       |                                                                                   |
| 11:20    | Same                               | The residual risk is simultaneous bookings: capacity is checked in code, not by the database, so two at the same moment could overbook. At our traffic that's unlikely, so I accept it for now and recommend a database constraint next. My tests don't cover load or accessibility, and mutation testing only covered the booking rules. | Clear and honest. Weigh the overbooking risk more openly, and log it as an issue. |

### 5. CI/CD and Git Practices (12:15 to 14:00)

| **Time** | **On screen**                      | **What Zara says**                                                                                                                                                  | **Marker's note**                                          |
|----------|------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------|
| 12:15    | ci.yml; ruleset                    | My pipeline runs on every pull request: lint, formatting, tests with an 85% coverage threshold, Bandit and pip-audit. A ruleset makes it required.                  |                                                            |
| 12:40    | A blocked pull request, then green | To test the gate, I put the overbooking defect back. The check failed and merging was blocked. I removed it, it went green, and I closed the pull request.          | Exactly the evidence the criterion asks for.               |
| 13:10    | git log --graph; closed issues     | My history: a branch per change, failing test then fix, Fixes and the issue number, merged by pull request, with AI recorded each time. All nine issues are closed. |                                                            |
| 13:40    | README                             | If I did it again, I'd set up the pipeline first, so it checked every fix. Thanks for watching.                                                                     | Good reflection, but it is still a gap in this submission. |
