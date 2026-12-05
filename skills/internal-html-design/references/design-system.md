# Design foundation

## Source

This is a snapshot of mindmodelmachines.com (`holding/tokens.css`, `writings/writing.css`, the landing and 404 pages) at commit `a5496f9`. Later site changes reach this package only when copied over deliberately. Documents carry the site's reading design, not its brand: no logo, blue band or pixel art.

## Typography and space

Legibility comes before decoration. `assets/theme.css` owns exact values; use its tokens and semantic classes. Reading text (`--ihd-body`) is 15.1px plus a quarter of 1% of the width, from 16 to 20px, at line height 1.5. Every other size, the column and all vertical space are counted from it.

| Role | Face | Size |
| --- | --- | --- |
| Prose, deck, short diagram phrases | Pagella / `IHD Serif` | body |
| Title | Pagella | 2 x body, line height 1.15 |
| Section heading, primary result | Pagella | 19/15 of body |
| Third-level heading | Pagella italic | body |
| Eyebrows, captions, dates, labels, table text, section numbers | Gillius / `IHD Sans`, drawn at 104% | 13/15 of body, never under 14px |
| Navigation and controls | Gillius | body |
| Quantities | Pagella, equal-width lining figures | as the context |
| Code | the system monospace | 0.85 to 0.875em |

There is one weight, regular. Titles stand out by size and space. `strong` shows as Pagella italic; a note's lead-in ("Assumption.") and note numbers are Gillius. `font-synthesis: none` prevents faked bold or italic, so never add `font-weight`. Latin and Greek subsets are bundled; Pagella lacks the rupee sign, which falls back. Supply a licensed face for other scripts and confirm rendered glyphs.

Text is ragged, never justified or hyphenated. No capitals or wide tracking, except a landing wordmark.

The reading column is 30 times the body size, about 65 characters. A figure may run wider than the text column (`--ihd-figure`, 640px plus its padding) so that chart labels keep their size; wide compositions are 1120px. Vertical space is counted in lines: half a line from a title to what it names, one between paragraphs, two around figures, four between sections, six before the footer.

## Visual language

White paper and one ink. Space separates; lines do not. A figure sits on a faint rounded panel (`--ihd-tint`, 10px radius) with no frame, and a panel inside a figure is white. Tables keep very light row rules. Other strokes must carry something: an axis, a bar's track, a limiting step. Links keep a faint warm underline. Buttons and fields have a 1px ink border, a 2px radius and a 44px target. Navigation words are warm grey (`--ihd-quiet`, on paper only) and darken on hover. Never put text in opacity or shadows.

Charts use direct labels, shapes, hatching and line styles. Warnings need an explicit word such as “Assumption”. A shade difference alone must not identify a series or state. Color is an authorized exception, not the default.

The palette is one ink on light paper. Series use only black-derived tones: `--ihd-series-1` (ink), `--ihd-series-2` (#4d4d4d) and `--ihd-series-3` (#8a8a8a). Each clears 3:1 on paper and on the panel and they sit about 2:1 apart; a fourth tone would not be distinguishable, so more than three series become small multiples. This rule overrides the palette of any chart skill for documents built here. Decorative rules use `--ihd-line`, which is too light to identify anything. Control borders use `--ihd-control-line` (ink) and bar tracks `--ihd-track-line` (#767676). The documents are light only: `color-scheme: light` is a decision, not an omission, and a dark set would need its own tones checked against the same 3:1 rule.

Essential figure labels must render at least 14px after scaling. A 16px label on a 900-unit SVG displayed at 450px is only 8px. Recompose that figure. The `ihd-svg-label`, `ihd-svg-value` and `ihd-svg-data` roles distinguish sans labels, serif phrases and equal-width quantities; chart-specific labels use `ihd-chart-label` and `ihd-chart-value`.

## Component contracts

| Pattern | Use |
| --- | --- |
| `.ihd-page`, `.ihd-reading`, `.ihd-wide` | Page shell and width tiers; one `h1`, logical headings, skip link to `main#content` |
| `.ihd-prose` | Reading container; combine with `.ihd-reading` when it needs the reading width |
| `.ihd-visual` | Inner visual container, after the figure's width is established; local diagram adaptation |
| `.ihd-hero`, `.ihd-deck`, `.ihd-meta` | Title and optional context |
| `.ihd-section`, `.ihd-section-heading` | Reading rhythm and optional numbering |
| `.ihd-figure`, `.ihd-fit-content` | A figure on its faint panel, or one at its intrinsic width; title above and caption below, inside the panel |
| `.ihd-landing`, `.ihd-wordmark`, `.ihd-ref`, `.ihd-landing-links` | The one-screen landing; see [compositions](compositions.md#landing-pages) |
| `.ihd-instrument` | The same faint panel around an apparatus or plot that is not a figure |
| `.ihd-diagram-wide`, `.ihd-diagram-small` | Equivalent compositions; unique IDs and only one exposed at a time |
| `.ihd-flow`, `.ihd-node`, `.ihd-arrow` | Wrapping HTML process nodes; connectors are decorative |
| `.ihd-split`, `.ihd-panel` | Comparisons that stack when their own space becomes insufficient |
| `.ihd-table-wrap`, `.ihd-figure-scroll` | Named, focusable local scroll region when preserving relationships needs it |
| `.ihd-number` | Numerical cells in equal-width serif figures; ordinary table cells use sans text |
| `.ihd-toc`, `.ihd-glossary`, `.ihd-footnotes` | Optional contents, definitions and source navigation. Inside `.ihd-doc` (contents first, then `main`) the contents become a sticky left rail from 80rem and an ordinary disclosure below it |
| `.ihd-s1`–`.ihd-s3`, `.ihd-line`, `.ihd-edge`, `.ihd-shape`, `.ihd-hatch`, `.ihd-ball`, `.ihd-pin` | The primitive kit; see [the visual grammar](visual-grammar.md) |
| `data-ihd-chart` placeholder | A chart drawn from data by `scripts/chart.py` at assembly: bar, grouped, stacked, line, range, tornado, waterfall, slope, scatter, matrix. See [visual recipes](visual-recipes.md#charts-from-data) |
| `.ihd-stockflow`, `.ihd-capacity`, `.ihd-swim`, `.ihd-callout` | Recipes for what builds up, which step limits, who does what and the parts of one thing |
| `.ihd-note`, `.ihd-disclosure`, `.ihd-margin-note` | Qualifications and optional depth; conclusions remain outside disclosures |
| `.ihd-controls`, `.ihd-result` | Labeled native controls and a complete static baseline |
| `.ihd-print-only`, `.ihd-screen-only` | Equivalent print alternatives for spatially dense figures |
| `.ihd-footer` | Quiet centered footer, with contact only when appropriate |

Do not put size containment on a shrink-to-fit figure itself. `.ihd-visual` goes inside a figure whose width has already been chosen. The standard container switches diagram compositions at 608px; choose another threshold in authored CSS when the content needs it. Legacy viewport classes remain supported.

See [visual recipes](visual-recipes.md) for layout choices, [the visual grammar](visual-grammar.md) for figures no recipe covers and [reading quality](reading-quality.md) for acceptance criteria. Existing classes and reader hooks remain usable. Previously delivered offline HTML does not change until deliberately repackaged.
