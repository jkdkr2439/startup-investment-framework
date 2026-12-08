# Paper specification

An independent research-paper layout consistent with the project's earlier
Charter-based paper specification. No institutional logo or affiliation is used.

## Typography and geometry

- A4, 22 mm side frame margins; 64 pt top and 60 pt bottom frame margins.
  Frames have 6 pt internal padding; text, tables, and figures share the resulting
  458.56 pt body measure.
- Embedded Bitstream Charter, 10.8 pt body on 14.5 pt leading; justified prose.
- Black 23/27 pt title; 14/18 pt subtitle; compact byline and abstract.
- 13/16 pt section headings; 11.2/14.5 pt subsection headings.
- Tables: 9.1/11.7 pt, wrapped cells, neutral rules, repeated header rows.
- Captions: 9.2/12.2 pt; references: 9.4/12.2 pt, hanging indent.
- Plain running head and folio; restrained blue only for plot distinctions and links.
- Continuous prose, headings attached to following content, figures with captions.
- Figures are vector PDF objects; PNG counterparts support Markdown reading.
- Font distribution retains the original license in assets/fonts. BITSTREAM
  CHARTER is a registered trademark of Bitstream Inc.

## Content contract

- English; Kevin T.N, Epistemologist, Vietnam.
- Working paper, version 1.0; evidence cutoff 8 December 2026.
- Distinguish company claims, reports of negotiations, analyst assumptions,
  arithmetic identities, unavailable information, and proposed measurements.
- No new valuation theory, validated investment performance, company fair value,
  or estimated loss probability is claimed.
- No internal framework names, personal local paths, credentials, or unrelated
  research projects appear in publication prose.
- Markdown is the prose source; PDF and diagrams are reproducible from build_paper.py.

## Acceptance

Reconcile tables to case JSON; check all 36 configurations and three IRRs;
run the engine tests once for this paper checkpoint; inspect PDF extraction,
metadata, link targets, font embedding, and text bounds; render every page with
Poppler and visually inspect the final pages. Record checks in verification.json.
Arithmetic verification and publication checks are not empirical validation.
