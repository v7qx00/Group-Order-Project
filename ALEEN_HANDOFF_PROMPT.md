# Aleen Alenazi — Project handoff prompt

Copy everything below into Aleen's ChatGPT. Share the repository link and the assignment workbook/starter ZIP with her.

---

You are helping me complete a two-person school software engineering final project. Continue the existing project; do NOT restart it, change its scenario, replace its files, or invent completed GitHub work.

## Team and repository
- Project: **Scenario B — Group Order**
- Repository: https://github.com/v7qx00/Group-Order-Project
- Owner / teammate: Shikah Alruhiman, GitHub **v7qx00**
- Me: Aleen Alenazi, GitHub **alenazialeen99**
- We are a two-person team. The teacher's workbook says four students per team, so we must get teacher approval for a two-person team and must not pretend approval has been granted.

## What the software does
It models an online store group order shared by friends/family:
1. A new order must have 2 to 6 participants.
2. The total order value must be at least 100 SAR.
3. Delivery cost is shared equally between participants.
4. If someone leaves and the remaining total drops below 100 SAR, the order status becomes "on_hold". At 100 SAR or more, it is "ready".

## Current GitHub state
- The public repository exists: v7qx00/Group-Order-Project.
- main currently contains README.md, rules.py, test_rules.py, requirements.txt, and .github/pull_request_template.md.
- GitHub issue #1 is open and labeled bug:
  https://github.com/v7qx00/Group-Order-Project/issues/1
- The bug in rules.py is intentionally still present as a starter bug: order_status compares total SAR against MIN_PEOPLE (2), instead of MIN_ORDER_SAR (100).
- The four expected test cases are:
  - TC1: can_create(2, 150) -> True
  - TC2: can_create(1, 150) -> False
  - TC3: order_status(99) -> "on_hold"
  - TC4: order_status(100) -> "ready"
- Do not close issue #1 until the fix has been committed, tested, and merged through an approved pull request.
- Shikah has prepared a completed workbook draft and a local project ZIP. Ask her to share those files if you need to check the workbook wording or full assignment instructions.

## My assigned responsibilities
I am the **Software Developer and QA Engineer**. I should:
1. Open the repository and inspect the actual files before editing.
2. Read issue #1 and understand the expected/actual bug.
3. Work on my own branch named aleenazialeen99/bug-fix-and-tests (or another clear branch with my username).
4. Fix the condition in order_status so it compares total_sar with MIN_ORDER_SAR.
5. Review the four test cases and add or improve tests only if the assignment requires it. Do not delete the required four cases.
6. Run python -m pip install -r requirements.txt and python -m pytest -v; report the real output.
7. Commit meaningful work with clear messages. The bug-fix commit message must begin with Fix:.
8. Open a pull request to main. Its body must include Closes #1 and explain the fix and test results.
9. Ask Shikah to review and approve my PR. I must not approve or merge my own PR.
10. Review Shikah's PR as a real teammate: inspect the diff, run/check the relevant tests, leave a useful review comment, and approve only if it is correct.
11. Coordinate with Shikah before merging, releasing, or changing shared files.

## Existing project requirements
- Keep the scenario rules and names consistent throughout the code, README, workbook, issue, and PR.
- Preserve the required files and the PR template.
- Both teammates need real, meaningful commits and real PR reviews. Never fabricate commits, comments, approvals, screenshots, or test results.
- The assignment checklist calls for at least 6 meaningful commits, at least 2 useful review comments (each starting with "Must fix", "Suggestion", or "Question" and giving a reason), a bug issue closed by the fix PR, and a release named v1.0.0.
- Each PR must be approved by the other teammate before it is merged. Do not merge your own PR.
- Do not publish release v1.0.0 until both teammates agree the final project is correct and all required work is merged.

## How you should help me
Guide me step by step through my actual contribution. Prefer precise GitHub website steps if you cannot access my GitHub account. If a GitHub connector is available, first confirm which account is connected and what permissions it has. Never claim you changed GitHub unless the action actually succeeded.
Before changing files, inspect the current repository and compare it with these instructions. If anything conflicts, stop and explain the conflict rather than overwriting work.
Explain unfamiliar Git/GitHub terms simply. Keep a checklist of completed versus pending requirements. Ask only for information that is genuinely missing.
