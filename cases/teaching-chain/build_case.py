"""Reproduce the fully synthetic operational chain and paper table."""
import hashlib
import json
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT/'src'))
from teaching_chain import run_chain


def main():
    result = run_chain(json.loads((ROOT/'examples/synthetic_case.json').read_text()))
    result['provenance'] = {p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in
                            ['src/investment_model.py','src/teaching_chain.py','examples/synthetic_case.json']}
    here = Path(__file__).resolve().parent
    (here/'results.json').write_text(json.dumps(result, indent=2)+'\n', encoding='utf8')
    lines = ['# Synthetic measurement-to-investor teaching chain','',
             '**No real participants, company measurements or causal experiments were used.**', '',
             'The input contains two invented cohorts: 80/1000 and 110/1000 paid conversions.',
             'Same definition, segment and 30-day window. Monthly transfer and same-month billing are assumptions.',
             'All other inputs come from the existing synthetic base-sale fixture; scenario probabilities remain null.', '',
             '| Variant | Conversion | End month | Investor receipt (USD) | Cash NPV (USD) |',
             '|---|---:|---:|---:|---:|']
    for s,r in zip(result['inputs']['scenarios'],result['output']['scenarios']):
        lines.append(f"| {r['id']} | {s['operating']['conversion']:.2f} | {r['end_month']} | {r['cash_receipts']:,.2f} | {r['cash_only_npv']:,.2f} |")
    lines += ['', 'The expensive variant tests the omitted cost dependency. The revised variant is a manual',
              'hypothesis, not evidence that conversion can be retained at lower cost. Each full monthly cash',
              'trace, profile, evidence record, binding and revision reason is preserved in results.json.',
              'The 28000 fixed cost was selected exploratorily: 20000, 22000 and 25000 survived;',
              '28000 and 30000 failed before financing. All checks are retained, not treated as observed data.', '',
              'Run: `python cases/teaching-chain/build_case.py`. Test: `python -m unittest discover -s tests -v`.']
    (here/'REPORT.md').write_text('\n'.join(lines)+'\n',encoding='utf8')
    print(json.dumps([{k:r[k] for k in ['id','status','end_month','cash_outflows','cash_receipts','cash_only_npv']} for r in result['output']['scenarios']], indent=2))

if __name__ == '__main__':
    main()
