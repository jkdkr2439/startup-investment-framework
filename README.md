# Startup Investment Framework — V0.2 computational foundation

An investor-position model of **what is committed, what might be received, what
can be lost, when cash becomes available, and which assumptions drive the result**.
It produces an exposure profile rather than a binary investment verdict.

**A foundational model for orientation.** This is a basic, suggestive starting
framework for structuring an analysis. Its variables and level of detail are not
fixed: depending on how you understand the system, your purpose and the context,
you can adjust, add or remove variables and change how deeply each process is
decomposed. Make those choices explicit and preserve clear definitions, assumptions,
dependencies and evidence. The framework is not an exhaustive checklist or a
universal formula that every case must follow.

Original concept: **Kevin T.N**. V0.2 system decomposition and code were produced
with AI assistance. The original [Vietnamese V0.1](startup-investment-framework-v0.1.md)
is preserved unchanged. This version is a tested computational prototype, not
an empirically calibrated investment forecasting model.

Current checkpoint: **11 system nodes, 37 numeric leaves, eight formula groups,
35 passing tests (28 financial, 7 bounded evidence-bridge/integration), four base
synthetic scenarios, a three-variant teaching chain and 15 original sensitivity cases**.
See [validation evidence](results/VALIDATION.md).

## Main theory and paper

The original theory is the parent framework; the executable model is a scoped
implementation and Discovery Loop is a case application. See [theory decomposition](THEORY.md)
for the three potential layers and all twelve inquiry groups, expanded into 39
process sketches and 42 illustrative measurement leaves. These are authored
conceptual structures, distinct from the 37 numeric inputs already implemented.

The English working paper is available as [PDF](output/pdf/startup-investment-framework.pdf)
and [Markdown](paper/paper.md): **Modeling Startup Investment as a System of
Transformations: From Seed, Growth, and Harvest to Measurable Investor Exposure**,
Kevin T.N, Epistemologist, Vietnam. Version 3.0 centers the theory; synthetic
scenarios check computation and Discovery Loop checks public-evidence readiness.
See the [paper package](paper/README.md) for its specification and reproduction steps.

The [completeness review](audit/COMPLETENESS_REVIEW.md) explains why twelve group
headings did not establish operational completeness. The [source inventory](audit/SOURCE_INVENTORY.md)
maps 89 original inquiry rows, including compound rows; this is not a count of
atomic variables. The [operational supplement](audit/OPERATIONAL_SPEC.md) defines
process, measurement, binding and profile records. The [executed teaching chain](cases/teaching-chain/REPORT.md)
connects synthetic counts to conditional investor cash and preserves an unfavorable
cost scenario. A general twelve-group harness and empirical validation remain open.

## Case application: Discovery Loop

[Discovery Loop public-evidence review, 8 December 2026](cases/discovery-loop/2026-12-08/REPORT.md)
finds insufficient public inputs for a defensible company valuation or calibrated
return distribution. It preserves unknowns and provides a separately labeled
[reverse-hurdle analysis](cases/discovery-loop/2026-12-08/REVERSE_HURDLES.md), with
36 arithmetic checks. Run it with:

```sh
python cases/discovery-loop/2026-12-08/build_case.py
```

## Read in this order

1. [Full theory decomposition](THEORY.md): seed, growth, harvest; all twelve groups,
   process sketches, measurement leaves, hypotheses and open implementation boundaries.
2. [Scoped computational decomposition](SYSTEM_MAP.md): hierarchy, process links,
   twelve-group mapping, terminal computational leaves and OPEN branches.
3. [Basic formulas and their conditions](FORMULAS.md): company cash, dilution,
   investor claims, returns, uncertainty and reverse break-even questions.
4. [Input/evidence contract](DATA_CONTRACT.md): units, missingness, timing and
   distinction between observations, forecasts and supplied assumptions.
5. [Computed synthetic example](results/WORKED_EXAMPLE.md): four scenarios and
   sensitivity analysis, with no claim that example weights are real probabilities.
6. [Source anchors](SOURCES.md) and [completeness review](audit/COMPLETENESS_REVIEW.md).

## Run now

Python 3.10+; standard library only. No API keys, AI service or GPU required.

```sh
python -m unittest discover -s tests -v
python tools/run_analysis.py
```

The analysis writes `results/scenario_results.json`, `results/sensitivity.json`
and `results/WORKED_EXAMPLE.md`. Monthly traces and input/engine hashes are kept.
To use a different explicit case:

```sh
python tools/run_analysis.py examples/synthetic_case.json --output results
```

`tools/build_example.py` regenerates the marked synthetic inputs;
`tools/build_registry.py` regenerates the machine-readable system/variable map.
These are authored modeling structures, not autonomously learned structures.

## Current executable boundary

One investor, one startup, one currency, monthly steps; a recurring-customer
business adapter; capacity and finite eligible prospects; cash shortfalls;
priced common-equity rounds; a simple single-holder preferred waterfall without
later rounds; cash/time exposure and supplied-weight scenario aggregation.

Separate outputs distinguish enterprise value, equity pool, contractual share,
actual cash receipt and unrealized mark. The example also demonstrates that an
attractive mean can coexist with substantial downside or illiquidity.

Real-world use next requires company data, actual investment terms, a justified
scenario set and probability/discount assumptions. Other business models,
multi-class capital structures, guarantees, jurisdiction-specific taxes and
portfolio dependencies require additional explicit adapters. These remain OPEN
instead of being compressed into arbitrary scores.
