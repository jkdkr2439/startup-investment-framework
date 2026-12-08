# Paper package

**Modeling Startup Investment as a System of Transformations**

*From Seed, Growth, and Harvest to Measurable Investor Exposure*

Kevin T.N, Epistemologist, Vietnam. Working paper v3.0, 8 December 2026.

This revision adds source-row traceability, operational contract fields, a tested
synthetic measurement-to-cash chain, claim-specific sufficiency criteria and two
detail appendices. Read the [completeness audit](../audit/COMPLETENESS_REVIEW.md),
[89-row inquiry ledger](../audit/SOURCE_INVENTORY.md) and
[operational supplement](../audit/OPERATIONAL_SPEC.md) with the manuscript.
The previous v2 is retained in archive/theory-v2 as a historical reference.

- [PDF](../output/pdf/startup-investment-framework.pdf)
- [English manuscript](paper.md)
- [Layout and publication specification](PAPER_SPEC.md)
- [Machine-readable checks](verification.json)
- [Rendered-page review](LAYOUT_REVIEW.md)
- [Underlying case and evidence ledger](../cases/discovery-loop/2026-12-08/REPORT.md)
- [Expanded theory map](../THEORY.md)
- [Original-to-paper coverage](THEORY_COVERAGE.md)
- [Earlier case-centered paper, archived](archive/discovery-loop-case-v1/discovery-loop-investment-readiness.pdf)

The theory is the primary subject. The synthetic study checks arithmetic and
modeling boundaries; Discovery Loop tests public-evidence readiness. Neither
validates all theoretical mechanisms empirically. No company fair value or
calibrated investment loss probability is claimed.

## Rebuild

From the project root, with Python 3.10+:

```sh
python -m pip install reportlab PyMuPDF
python tools/build_theory.py
python audit/build_source_ledger.py
python cases/teaching-chain/build_case.py
python cases/discovery-loop/2026-12-08/build_case.py
python paper/build_paper.py
python paper/verify_paper.py
```

The builder uses the included licensed Charter and STIX fonts. It creates four vector
figure PDFs, matching PNG previews, and the publication PDF. The manuscript
is the prose source; rebuilding does not overwrite it. The arithmetic engine
uses the Python standard library. The final paper checkpoint also ran:

```sh
python -m unittest discover -s tests -v
```

For independent page rendering, install Poppler and run:

```sh
pdftoppm -r 100 -png output/pdf/startup-investment-framework.pdf tmp/pdfs/framework-page
```

Create the temporary output directory first if it does not exist. Rendered pages
are review intermediates, not additional manuscript editions. Recheck visual layout
after changes; verification.json covers arithmetic and artifact checks, not visual
judgment, semantic completeness or empirical validation. Public sources may change after the cutoff.
