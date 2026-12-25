# Group Order Split — QA Test Report

Scenario B — Group Order  
Tested on 25 December 2026.

## Test execution

The original Python files and requirements were fetched from the live GitHub main branch at commit 919a9dc61ba8c51af9f995d0764cd76501cf84be. The supplemental tests were then added locally. Tests were executed in a Python 3.12.16 virtual environment with pytest 9.2.0, with ChatGPT assistance.

Commands to reproduce from the repository root:

```bash
python -m pip install -r requirements.txt
python -m pytest -v
python -m pip check
```

- Original suite: 4 passed.
- Expanded suite: 18 passed in 0.06 seconds, 0 failed.
- Dependency check: No broken requirements found.

## Test cases

| ID | Purpose | Input | Expected | Actual | Result |
|---|---|---|---|---|---|
| TC1 | Minimum participant count | can_create(2,150) | True | True | PASS |
| TC2 | Below minimum participants | can_create(1,150) | False | False | PASS |
| TC3 | Just below hold threshold | order_status(99) | on_hold | on_hold | PASS |
| TC4 | Exactly hold threshold | order_status(100) | ready | ready | PASS |
| TC5 | Max participants, minimum order | can_create(6,100) | True | True | PASS |
| TC6 | Above maximum participants | can_create(7,100) | False | False | PASS |
| TC7 | Zero participants | can_create(0,150) | False | False | PASS |
| TC8 | Negative participants | can_create(-1,150) | False | False | PASS |
| TC9 | Below minimum order | can_create(2,99) | False | False | PASS |
| TC10 | Exactly minimum order | can_create(2,100) | True | True | PASS |
| TC11 | Zero total | can_create(2,0) | False | False | PASS |
| TC12 | Negative total | can_create(2,-1) | False | False | PASS |
| TC13 | Zero remaining total | order_status(0) | on_hold | on_hold | PASS |
| TC14 | Above minimum total | order_status(101) | ready | ready | PASS |
| TC15 | Equal delivery, two people | person_share(30,20,2) | 40.0 SAR | 40.0 SAR | PASS |
| TC16 | Equal delivery, four people | person_share(30,20,4) | 35.0 SAR | 35.0 SAR | PASS |
| TC17 | Fractional delivery, six people | person_share(30,25,6) | approx. 34.1667 SAR | approx. 34.1667 SAR | PASS |
| TC18 | Free delivery | person_share(30,0,2) | 30.0 SAR | 30.0 SAR | PASS |

## Scope and limitations

The rule functions meet the Scenario B requirements. The original four tests and rules.py are unchanged. The additional tests cover the upper participant limit, invalid counts and totals, values at and above the minimum, and equal delivery shares.

The starter contains rule functions, not a shopping interface or database. person_share assumes a valid positive participant count. Money is not rounded to halalas. The additional tests are supplemental to the four required workbook cases.

GitHub Actions has not been run. The test results above are from the local execution, not remote CI. Re-run the suite after approval and merge before publishing the release.
