# Hapag-Lloyd 2026 guidance tracker

Tracks Hapag-Lloyd's 2026 guidance against reported quarterly figures, and forecasts the full year from assumptions with documented sources.

## Structure
- data/raw: original documents (PDF reports), never edited. The PDFs are not committed; download them from the links below.
- data/clean: cleaned figures with source and page number
- src: calculation code
- memo: the accompanying memo ([PDF](memo/memo.pdf), [Markdown](memo/memo.md))

## Quarterly update
1. Add the new figures to data/clean/inputs.csv with full source and page number.
2. Rerun the calculations: `python src/guidance_check.py`, then `python src/q4_scenarios.py` (Python 3, no packages needed).
3. Update the memo.

## Data notes
- Guidance covers the Group only. Hapag-Lloyd publishes no 2026 figures for the Liner Shipping segment, so those values are blank with a note.
- "Liner" means the Liner Shipping segment. "Group" also includes Terminal & Infrastructure.
- Q1, Q2 and Q3 values are for the single quarter. Rows with period "9M 2026" are year to date.
- Quarterly revenue, EBITDA and EBIT: EUR values come from the financial reports, USD values from the investor reports.
- TTEU = thousand TEU.

## Sources
Annual and quarterly reports from Hapag-Lloyd's [investor relations page](https://www.hapag-lloyd.com/en/company/ir/publications/financial-report.html). Do not add internal or non-public data to this repo.

- [Annual Report 2025](https://www.hapag-lloyd.com/content/dam/website/downloads/ir/HLAG_FY_2025_EN.pdf)
- Q1 2026: [financial report](https://www.hapag-lloyd.com/content/dam/website/downloads/ir/HLAG_Q1_2026_EN.pdf), [investor report](https://www.hapag-lloyd.com/content/dam/website/downloads/ir/HLAG_Investor_Report_Q1_2026.pdf)
- H1 2026: [financial report](https://www.hapag-lloyd.com/content/dam/website/downloads/ir/HLAG_H1_2026_EN.pdf), [investor report](https://www.hapag-lloyd.com/content/dam/website/downloads/ir/HLAG_Investor_Report_H1_2026.pdf)
- 9M 2026: [financial report](https://www.hapag-lloyd.com/content/dam/website/downloads/pdf/HLAG_9M_2026_EN.pdf), [investor report](https://www.hapag-lloyd.com/content/dam/website/downloads/pdf/HLAG_Investor_Report_9M_2026.pdf)
- [Ad hoc releases](https://www.hapag-lloyd.com/en/company/ir/financial-news/ad-hoc-messages.html)
