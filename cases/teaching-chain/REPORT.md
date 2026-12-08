# Synthetic measurement-to-investor teaching chain

**No real participants, company measurements or causal experiments were used.**

The input contains two invented cohorts: 80/1000 and 110/1000 paid conversions.
Same definition, segment and 30-day window. Monthly transfer and same-month billing are assumptions.
All other inputs come from the existing synthetic base-sale fixture; scenario probabilities remain null.

| Variant | Conversion | End month | Investor receipt (USD) | Cash NPV (USD) |
|---|---:|---:|---:|---:|
| baseline | 0.08 | 60 | 719,087.00 | 96,158.58 |
| expensive_variant | 0.11 | 11 | 0.00 | -208,079.35 |
| revised_variant | 0.11 | 60 | 982,159.43 | 226,952.07 |

The expensive variant tests the omitted cost dependency. The revised variant is a manual
hypothesis, not evidence that conversion can be retained at lower cost. Each full monthly cash
trace, profile, evidence record, binding and revision reason is preserved in results.json.
The 28000 fixed cost was selected exploratorily: 20000, 22000 and 25000 survived;
28000 and 30000 failed before financing. All checks are retained, not treated as observed data.

Run: `python cases/teaching-chain/build_case.py`. Test: `python -m unittest discover -s tests -v`.
