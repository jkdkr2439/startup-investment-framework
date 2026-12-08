# Discovery Loop: can public information support a valuation?

**As of 8 December 2026. Result: sufficient for a structured investment thesis and
conditional price hurdles; insufficient for a defensible company fair-value range
or calibrated investor return/loss probabilities.**

The target is the external AI research company Discovery Loop. Kevin T.N's local
paper *If You Want to Compete with Discovery Loop* is a conceptual mechanism
exercise. Its toy experiments are not evidence of the company's capabilities,
customers, assets or economics.

## 1. Dated evidence and its limits

| Item | What the reviewed source supports | What it does not establish |
|---|---|---|
| Company and approach | The company names Jeff Dean, Sanjay Ghemawat, Quoc Le and Oriol Vinyals as founders; initial work targets ML experimentation and internal use [D1, D2] | A customer market, priced product or commercial advantage |
| Financing | The 2 December update reports a closed USD 1.2 billion seed round [D3, D4] | Post-money value, stake sold, cash remaining or seniority terms |
| Team and technical activity | That update reports 43 team members, over 5,000 automated loops and a productivity claim of at least 10 times [D3] | Independent replication, cost-normalized benefit, accepted-discovery rate or revenue |
| External interest | Early results were shared with a small group of companies [D3] | Paid customers, signed contracts, renewals or conversion |
| Historic valuation reports | Reuters relayed September discussions around USD 50 billion and earlier talks around USD 10 billion, expressly qualified [D5] | A completed round at either number, or a reliable pre-/post-money interpretation |
| Later qualification | A December secondary account of FT reporting disputes the 50-billion figure without supplying a replacement [D6] | An independently verified alternative valuation; the FT original was not directly read |

The August and December seed announcements are not added together as separate
funding amounts. The disclosed seed total is not a bank balance or a valuation
floor. Reputation and financing access are relevant evidence, but are not
converted into a numerical success probability.

The reviewed primary pages do not provide a financial operating history, public
price list, paid-customer count, unit economics, reproducible technical benchmark
or the investment contract. This is a bounded search result, not proof that such
information does not exist privately. Search results also included a database
stage label suggesting revenue; without an amount or underlying document it is
not a usable revenue observation.

## 2. Apply the twelve-group framework

| Group | Current evidence boundary | Needed to make it calculable |
|---|---|---|
| Seed/product | Research direction and self-reported execution | Defined external product, accepted outputs and a matched baseline |
| Market/demand | Stated interest from unnamed organizations | Buyer segment, budget owner, paid pilots, contract pipeline and sales cycle |
| Capital mechanism | Historical aggregate seed proceeds | Entry price, pre/post basis, cap table, preference, pro-rata rights and reserves |
| Founder | Named team and prior technical history | Evidence of current execution under matched resources; key-person dependencies |
| Team | Reported headcount | Payroll/equity costs, hiring plan, productivity definition and continuity |
| Production | Claimed internal infrastructure and loop activity | Compute spend, accepted improvements per run, human review and integration cost |
| Distribution | No priced external channel found in reviewed material | Procurement process, acquisition cost, sales capacity and partner economics |
| Value capture | No usable revenue or margin series found | Contract receipts, licensing/services terms, costs and collection timing |
| Ecosystem | Broad research-automation thesis | Specific substitute, switching cost, IP/data rights and dependence on compute providers |
| Environment | Business context is identifiable | Contractual compute commitments, relevant jurisdictions and operational restrictions |
| Stability/scalability | Capital access is reported | Unrestricted cash, committed spend, net burn, runway and scale response |
| Timing | Public launch and funding dates | Product milestones, further funding dates, revenue onset and credible liquidity routes |

No arbitrary completeness score is assigned. A missing cap table can block an
investor payout calculation even if many descriptive fields are populated.

## 3. Why a company valuation is currently underidentified

**DCF:** contract revenue, costs, future investment, taxes and a justified discount
convention are missing. There is no supported expected cash-flow stream to discount.

**Last-round reference:** a raise amount without price/share, ownership sold and
pre/post convention does not identify the company's value or this investor's rights.

**Comparables/exit multiples:** product category, commercial mix and financial
denominator are unresolved. Selecting a peer multiple first would conceal those gaps.

**Replacement cost:** team size does not identify compensation, compute, IP rights
or the cost of reproducing useful technology. Replacement spending also need not
equal transferable asset value or an investor's economic return.

**Net-asset floor:** announced proceeds are not cash net of debt, commitments and
senior claims. Even verified cash would not automatically be distributable to a
new shareholder. No defensible price floor is established by the announcement.

Therefore `company_fair_value`, `current_confirmed_post_money`, `expected_ROI`,
`loss_probability`, `burn_rate` and `runway` remain null in the case ledger.

## 4. Useful computation: reverse the question

Instead of inventing an expected exit, ask what exit would be required at a
specified entry price. Assume a single common-equity purchase, no fees, taxes,
follow-on payments or interim distributions. Let:

- `V0` = hypothetical post-money equity value at entry;
- `J` = investor ticket, with initial ownership `J/V0`;
- `d` = fraction of that ownership retained after dilution (e.g. 0.70);
- `r` = desired annual return; `T` = years;
- `Eexit` = distributable equity pool after debt and transaction costs.

Then investor receipt is `(J/V0)*d*Eexit`, so the conditional hurdle is:

\[
E_{exit}^{required}=V_0(1+r)^T/d.
\]

These are required outcomes, not predictions or fair values. The actual company's
pre/post basis and contractual rights are unknown. Ten and fifty billion are used
only as hypothetical numerical inputs motivated by historical headlines; twenty-five
billion is an additional analyst-selected sensitivity, not a reported valuation.

See [computed reverse-hurdle table](REVERSE_HURDLES.md). It also shows the conditional
receipt/ROI for a hypothetical USD 1 million ticket. No occurrence probability is
assigned. Sale value means the equity pool, not enterprise value or revenue.

## 5. Follow the value mechanism further down

For a research-automation business, the next useful leaf is not simply "number
of loops." It is the cost and benefit of an independently accepted useful result:

`cost per accepted result = (all experiment compute + failed attempts + human
review + integration cost) / accepted results`.

If the denominator is zero, the ratio is undefined, not zero cost. Compare it
with a matched baseline at equivalent quality and resources. Measure transfer to
an external task and sustained benefit after integration, not just internal speed.

For a potential enterprise buyer, estimate mutually nonoverlapping benefits:
verified compute savings, redeployable labor capacity, or value of reaching a
result earlier, less deployment and error costs. Avoid double-counting time and
labor benefits. That establishes a conditional buyer benefit, not actual willingness
to pay. A paid pilot and renewal test the missing connection.

Company cash would then depend on paid engagements, licensing or another explicitly
chosen model, minus delivery compute, research spend, staff, support and other
obligations. These are proposed business branches, not asserted company plans.
The current subscription adapter is not automatically applicable: an internal
research lab, licensing platform and project-based R&D service have different
timing, costs and risk. The investor cash/ownership core is reusable after the
appropriate operating adapter and actual terms are bound.

## 6. Highest-value next information

1. **Deal economics:** current round documents, fully diluted cap table, preference
   stack, secondary versus primary shares and pro-rata/follow-on obligations.
   These determine what a given ticket actually buys.
2. **Survival economics:** current unrestricted cash, committed compute/leases,
   payroll, planned research spend, runway and financing milestones.
3. **Commercial evidence:** paid pilot contracts, recognized/collected revenue,
   renewal rights, delivery costs and the intended external product.
4. **Technical-to-economic bridge:** reproducible evaluations, accepted-result
   rate, all-in cost versus baseline, external transfer and IP ownership.
5. **Exit conditions:** realistic buyers/routes, dilution scenarios and time to
   liquidity. These precede any probability-weighted return estimate.

No contact or data-room request has been sent. This list is the next measurement
plan, not information assumed to have been received.

## Source register

- **D1:** [Discovery Loop website](https://www.discoveryloop.com/), primary company description, reviewed 8 December 2026.
- **D2:** [Announcing Discovery Loop](https://www.discoveryloop.com/blog/announcing-discovery-loop/), 5 August 2026, primary announcement.
- **D3:** [Our Seed Round](https://www.discoveryloop.com/blog/our-seed-round/), 2 December 2026, primary company update. Performance remains self-reported.
- **D4:** [Reuters, December funding report](https://www.investing.com/news/stock-market-news/exgoogle-chief-scientist-jeff-deans-ai-startup-discovery-loop-raises-12-billion-in-seed-round-5062276), 2 December 2026; repeats attributed company information, not an independent financial audit.
- **D5:** [Reuters via CNA, reported valuation talks](https://www.channelnewsasia.com/business/ai-startup-discovery-loop-seeks-around-50-billion-valuation-business-insider-reports-6379771), 11 September 2026; relays Business Insider reporting about talks.
- **D6:** [Investing.com account of FT reporting](https://ca.investing.com/news/stock-market-news/former-google-chief-scientist-jeff-dean-raises-12-billion-for-ai-startup--ft-4991211), 2 December 2026; secondary reporting, not the directly reviewed FT original.

Research boundary: public announcements, current company blog index, site-directed
pricing/benchmark searches and reporting on the financing/valuation. No exhaustive
claim about every public document or access to private financial statements is made.
