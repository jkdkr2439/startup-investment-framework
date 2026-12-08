# Publication checkpoint

Reviewed 8 December 2026. Final PDF: nine A4 pages.

## Numerical and content checks

- The existing engine suite completed: 28 tests passed.
- All 36 case configurations reconcile to the closed-form hurdle and the stored
  NPV residual tolerance; the three investor IRRs match the two-flow expression.
- 108 comparisons confirm the stated monotonic relationships in this grid.
- Both numerical tables match the case data; the eight-year illustration is
  checked separately. The other two tables are qualitative evidence maps.
- All 59 checked prose/caption/reference blocks survive PDF extraction.
- Seven external reference links resolve to the intended URL targets in the PDF;
  the reference set and in-text citation numbers agree. This is a link-target
  check, not an automated guarantee of perpetual website availability.
- Unknown company values remain null; scenario probabilities remain absent.
- No new company valuation or calibrated return estimate has been produced.

## Visual review

Every page was rendered with Poppler at 110 dpi. Individual pages were inspected,
followed by a complete final contact sheet after the last table-width adjustment.
The final results page was also inspected at full rendered size.

| Page | Reviewed elements | Result |
|---|---|---|
| 1 | Title, byline, abstract, introduction, footer | Legible, no overflow |
| 2 | Evidence methods and wrapped qualitative table | Cells fit; source qualifications retained |
| 3 | System decomposition and vector workflow | Labels clear; arrows and caption separated |
| 4 | Information requirements and first equation | Table aligned to prose; equation legible |
| 5 | Equation derivation, assumptions, result setup | Introductory sentence stays with equation |
| 6 | Both numerical tables and sensitivity chart | Numeric columns aligned; units and conditions visible |
| 7 | Value-transmission figure and measurement process | Caption and labels clear; no crossing connectors |
| 8 | Validation, reproduction commands, limits | Code block fits; no clipped text |
| 9 | Continued limitations, measurement agenda, references | References fit; source links retained |

Three Charter faces are embedded in the main PDF. Figures remain vector objects.
The body, table, and figure widths are consistent. No blank pages, missing-glyph
boxes, visible text collisions, or clipped captions were observed. The renderer
emitted system font-map warnings for Symbol and ArialUnicode; neither is used
for the paper's main text or diagrams, and the rendered content was intact.

## Publication hygiene

The publication text, PDF metadata, and embedded link targets were scanned for
absolute local paths, file URLs, internal framework names, and recognizable
credential patterns. No matches remained. The PDF metadata contains the intended
title, author, subject, and generic builder identity. This targeted inspection is
not a claim of an exhaustive security audit.

Intermediate page renders are isolated under the ignored tmp directory. There is
one final manuscript PDF in output/pdf; figure PDFs are separately named assets.
No upload, external message, or repository publication was performed.

## Artifact identity

Final PDF SHA-256:
`96afacb9a06c95b21a22e4f32cd218fcc381a1a70b8d3920590b1b63e8259e74`

Manuscript SHA-256:
`5cdc9c3af2bdc035318244e3908a8634c59965b830de91ec7520d4ccc3c98eca`

Machine-readable results are in verification.json. During verification, the path
scanner initially matched the tail of an HTTPS scheme; its drive-letter boundary
was corrected. The prose comparison was also adjusted to exclude running headers
and footers between paragraphs spanning pages. These were checker issues, not
changes to financial results. Arithmetic and layout checks establish artifact
consistency, not the predictive validity of the investment framework.
