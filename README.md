# Group Order Split

## Scenario B — Group Order

Group Order Split models an online store group order shared by friends or family.

### Rules
- A new group order must have **2 to 6 participants**.
- The order total must be at least **100 SAR**.
- Delivery cost is shared equally between participants.
- If someone leaves and the remaining order total falls below **100 SAR**, the order is placed **on hold**.

### Project files
- `rules.py` — core group-order rules.
- `test_rules.py` — four boundary test cases (TC1–TC4).

### Run the tests
Install pytest, then run:

```bash
python -m pip install -r requirements.txt
python -m pytest -v
```

### Team
- **Shikah Alruhiman** — GitHub: [@v7qx00](https://github.com/v7qx00)
- **Aleen Alenazi** — GitHub: [@alenazialeen99](https://github.com/alenazialeen99)

This is currently a two-person team. The assignment workbook specifies four students per team, so teacher approval for a two-person team must be confirmed before submission.
