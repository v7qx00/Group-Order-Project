# Group Order Split

## About

Group Order Split helps friends and family place a shared online-store order while following the 2–6 participant limit and the 100 SAR minimum.

## How to use it

1. Start a group order and make sure there are 2 to 6 participants.
2. Add the items and check that the order total is at least 100 SAR; the delivery cost is shared equally.
3. If someone leaves and the remaining total falls below 100 SAR, the order status becomes "on_hold"; otherwise, it is "ready".

## How to add a change

1. Create your own branch from the latest `main` branch and make your change there.
2. Commit the change with a clear message, then open a pull request to `main` using the repository template.
3. Ask a teammate to review and approve the pull request before it is merged; never merge your own pull request.

## Team

- **Shikah Alruhiman** — Product Owner and QA Tester — GitHub: [@v7qx00](https://github.com/v7qx00)
- **Aleen Alenazi** — Software Developer and QA Engineer — GitHub: [@alenazialeen99-tech](https://github.com/alenazialeen99-tech)

The workbook specifies four students per team. This project currently has two members, so teacher approval for a two-person team must be confirmed before submission.

## Tests

Install the test dependency and run the test suite:

```bash
python -m pip install -r requirements.txt
python -m pytest -v
```
