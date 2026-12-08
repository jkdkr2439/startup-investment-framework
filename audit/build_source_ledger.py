"""Source-row inventory plus authored operational prompts; not a completeness score."""
import hashlib
import json
from pathlib import Path
import re
ROOT=Path(__file__).resolve().parents[1]
# One authored expansion per source inquiry row, in source order. Compound rows
# remain compound here; a case-specific registry must split them before execution.
PROMPTS={
1:'''Count components under an explicit ontology; record interfaces and inclusion rules.
Count comparable products under dated search and equivalence criteria; absence in a search is not uniqueness.
Record similarity dimensions, comparison objects and a reproducible rubric; do not infer value from similarity.
Test whether users recognize and choose the difference on a specified task; retain baseline outcomes.
Compare outcome vectors for baseline, addition and rearrangement; estimate interaction only under a suitable design.
Measure qualified exposed-to-trial fraction with unique units, offer and window.
Measure cohort retention at a stated age and activity criterion; retain attrition and denominator.
Measure switching from the actual substitute; record cash, time, effort and durable adoption.
Estimate imitation time and cost under a defined competitor capability; label forecasts and uncertainty.
Measure integration effort, cost, quality and complexity when adding a function; test maintenance consequences.''',
2:'''Define segment membership and count reachable people or organizations; preserve date and geographic scope.
Measure market transactions and currency per year under a defined market boundary; separate total and serviceable scope.
Calculate growth from comparable periods and definitions; report real versus nominal basis if relevant.
Construct future size and direction scenarios with driver assumptions; avoid treating a projection as observed demand.
Operationalize experienced problems and proposed latent need through tasks and behavior; do not equate stated interest with need.
Measure awareness with a declared question/rubric, baseline and sample; distinguish aided recognition.
Record existing alternatives and usage shares within the same segment and window.
Count need-occurrence episodes per eligible unit per period, separately from product use.
Count actual uses per retained user per period; distinguish repeated events from unique users.
Record budget or income range and actual purchasing constraints; affordability is not willingness to pay.
Test actual offers and prices where feasible; separate stated willingness from purchases.
Keep conversion and retention as separate cohort ratios with their own windows and denominators.
Measure cost per unique qualified information exposure; allocate shared channel expense once.
Measure comprehension of the proposed usefulness under a specified rubric and task.
Compare knowledge and behavior after education against a control; record confounding and attrition.
Measure aware-to-trial transition with matched cohort identity and elapsed time.
Measure trial-to-paid transition separately from first-contact-to-paid conversion.
Record the distribution of conversion delays and right-censoring; do not use only successful converters.
Allocate education cost to resulting customers under an attribution convention; avoid adding an overlapping CAC twice.''',
3:'''Record each initial and subsequent cash contribution, date, currency, recipient and commitment status.
Inventory technology, people, assets and access by quantity, availability and obligation; monetize only with a defensible basis.
Record tranche count, dated amounts and funding order; identify any tranche not yet committed.
Specify milestone acceptance, verifier, deadline and consequences for release or refusal of funds.
Compute ownership from issuance and fully diluted capitalization; retain each dilution event and cash subscription.
Record voting, veto, information and control rights structurally; do not convert them to an arbitrary score.
Specify spending approval, reporting frequency, access and corrective action; record actual oversight performance.
Map benefit sharing to contractual fractions and priority order; reconcile the distributable pool and all recipients.
Declare capital opportunity cost or discount convention; do not charge the same return twice.
Track the timing and amount of realized recovery; keep paper marks and proceeds distinct.
Calculate returns from dated investor outflows and receipts under explicit exit and valuation assumptions.
Represent guarantees, seniority and loss sharing contractually; unsupported instruments block the corresponding calculation.''',
4:'''Evaluate expertise through bounded problem framing and accepted solutions; distinguish familiarity from transfer.
Measure accepted execution quality, cost and completion time on assigned tasks; retain failed attempts.
Record feedback, time to learn, changed procedure and performance on another task; an update alone is not progress.
Observe management through team output and operating stability under defined resources and task mix.
Observe organization through role/interface coordination and accepted joint output at a stated scope.
Measure accepted output per relevant resource, with quality and boundary fixed; report time and cash separately.
Compare adaptation before and after changed conditions; retain the intervention and alternative explanations.
Test training and handoff through successor output with declared assistance and familiarity.
Archive dated forecasts before outcomes, score errors on comparable targets and inspect calibration where repeated probabilistic forecasts exist.
Track detection-to-correction latency, repair cost and retested effect; preserve unresolved and recurrent errors.''',
5:'''Split headcount, monthly payroll, accepted output per person-period, errors and turnover into distinct records with consistent staffing scope.
Track hiring, training and handoff time and cost separately; record time until accepted independent output.
Measure coordination hours/cash, continuity and key-person dependency through bounded absence or replacement scenarios.
Compare matched team configurations and joint output; complementarity cannot be inferred by summing individual ratings.''',
6:'''Allocate materials, energy and production resources per attempted and accepted unit; reconcile costs without overlap.
Measure cycle time, sustainable capacity and utilization at a declared quality and load; specify denominators.
Record defects, waste, quality and reproducibility across batches/operators; distinguish rejection from rework.
Schedule maintenance and upgrade cash, downtime and restored capability; separate recurring and capital spending.
Test technical feasibility under required conditions and inventory critical technologies and dependencies.''',
7:'''List channels, unique qualified reach and cost per exposure; deduplicate shared audiences.
Separate CAC, conversion, customer growth and referral transitions; record attribution assumptions and time windows.
Measure fulfillment delay and logistics cost per delivered product; distinguish promises from accepted delivery.
Calculate each channel share of revenue and new customers using consistent periods and nonoverlapping attribution.
Estimate alternative-channel setup cost, delay, eligibility and achievable reach; label untested forecasts.''',
8:'''Reconcile price, unique customers, transaction frequency and revenue by product/segment and period.
Reconcile gross profit, variable, fixed and operating expenses to a declared cost boundary; avoid duplicate costs.
Separate revenue LTV from contribution LTV and define churn and retention; constant-rate approximations require stationarity.
Track unrestricted cash, obligations, net burn and runway on dated schedules; do not divide by nonpositive or unstable burn.
Measure customer time, cash and quality benefits against an actual alternative; do not double-count the same benefit.''',
9:'''Define direct/indirect competitors and substitutes; measure dated shares, prices and growth within a common market boundary.
Record customer switching money, time, effort and contractual friction; measure realized switching when possible.
Estimate copying time, cost and barriers under a defined challenger capability and access; keep uncertainty explicit.
Inventory substitute suppliers, platform and partner dependence, concentration and common-cause exposure.
Test or estimate disruption replacement time, cost, downtime and lost quality; distinguish contracted backup from intention.''',
10:'''Define which inflation, interest, income, adoption, geography and infrastructure measures enter which mechanism, currency and period.
Identify applicable compliance obligations and costs; assess cultural fit through specific tasks and behavior rather than a country score.
Construct joint policy, technology, demand and supply shock paths with timing and shared dependencies.
Record relevant economic, political, legal and social constraints and how they change model validity or resources.''',
11:'''Compute dated runway and stress revenue decreases/cost increases; maintain correlated shock assumptions.
Measure expansion speed, total expansion cost and marginal capacity cost under retained quality and resources.
Define the inventory of eligible processes; report separately standardized/eligible and automated/eligible counts or declared workload shares.
Measure founder dependence through handoff, support limits, replacement time and retained performance.
Reproduce a system unit and record setup/ramp time, cost and continuing support burden.
Test quality at load, bottlenecks, disruption and recovery against predeclared acceptance thresholds.''',
12:'''Sequence market entry, product completion and demand formation dates with prerequisites and uncertainty.
Separate operating break-even, investor cash payback and independent operation; specify each criterion and first attainment time.
Compare useful lifetime with competitor arrival, technical obsolescence and demand change under dated scenarios.
Record usage cycles, intervention delays, resource depletion and replenishment; trace whether resources arrive before obligations.'''
}

def main():
    source=ROOT/'startup-investment-framework-v0.1.md'
    rows=[];group=None;index=0
    for line_no,line in enumerate(source.read_text(encoding='utf8').splitlines(),1):
        m=re.match(r'### 5\.(\d+)\. (.+)',line)
        if m:group=int(m[1]);index=0
        if line.startswith('## 6.'):group=None
        if group and ((line.startswith('| ') and not line.startswith(('| Biến','| Năng lực'))) or line.startswith('- ')):
            if line.startswith('|---'):continue
            index+=1
            rows.append(dict(id=f'G{group:02}-{index:02}',group=group,source_line=line_no,source_text=line,
                             operational_prompt=PROMPTS[group].splitlines()[index-1],
                             paper_destination=f'Section 4.{group}',
                             contract_destination='audit/OPERATIONAL_SPEC.md',
                             v2_traceability='Group prose existed; no individual source-row mapping was supplied.',
                             status='Mapped to an authored operational prompt; case-specific records and empirical support remain required.'))
    assert len(rows)==89
    assert all(sum(r['group']==g for r in rows)==len(PROMPTS[g].splitlines()) for g in PROMPTS)
    result=dict(source=source.name,source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
                count_unit='source inquiry row, not atomic variable',inquiry_rows=89,
                warning='Row coverage is not operational or empirical completeness. Compound rows require further decomposition.',rows=rows)
    here=Path(__file__).resolve().parent
    (here/'SOURCE_INVENTORY.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    lines=['# Source inquiry ledger','',
           'This English audit maps every inquiry row in source section 5. Exact Vietnamese wording and line numbers are preserved in SOURCE_INVENTORY.json.',
           'There are **89 source rows**, not 89 atomic variables. Compound rows still require case-specific splitting.',
           'The prompts are authored operational expansions, not measured facts or a claim that every adapter exists.',
           'V2 had group-level prose but no individual row ledger. A source-row count cannot be compared with the 42 illustrative leaves as a coverage percentage.','']
    for g in PROMPTS:
        lines += [f'## Group {g}: paper section 4.{g}','']
        for row in [r for r in rows if r['group']==g]:
            lines += [f"**{row['id']} (source line {row['source_line']}).** {row['operational_prompt']}",'']
    lines += ['## What this inventory does not cover','',
              'Method requirements outside source section 5 are audited in COMPLETENESS_REVIEW.md. Every case must instantiate definitions, units, boundaries, evidence, dependencies and dispositions using OPERATIONAL_SPEC.md. The generic prompts do not establish case data, causal identification or exhaustive startup coverage.']
    (here/'SOURCE_INVENTORY.md').write_text('\n'.join(lines)+'\n',encoding='utf8')
    print(json.dumps({'source_rows':len(rows),'source_sha256':result['source_sha256']}))

if __name__=='__main__':main()
