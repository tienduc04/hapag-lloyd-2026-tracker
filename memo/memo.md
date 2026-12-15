# Can Hapag-Lloyd reach its 2026 guidance?

Ryan · Data as of 15 December 2026 · [Repository](https://github.com/tienduc04/hapag-lloyd-2026-tracker)

## Question

On 11 November 2026 Hapag-Lloyd raised its 2026 outlook for the third time, to Group EBITDA of USD 4.6 to 5.0 billion and Group EBIT of USD 2.0 to 2.4 billion. What does the fourth quarter have to deliver, and how far can the freight rate move before the company misses that range?

**Answer:** Q4 has to roughly repeat Q3. If volume and unit costs stay at Q3 levels, the average freight rate can fall only about 3% before the full year drops below the range. A 10% fall misses it clearly.

## Where the company stands

| USD million | 9M actual | Full-year guidance | Q4 needed | Q3 actual |
|---|---|---|---|---|
| Group EBITDA | 3,048 | 4,600 to 5,000 | 1,552 to 1,952 | 1,726 |
| Group EBIT | 1,104 | 2,000 to 2,400 | 896 to 1,296 | 1,085 |

The midpoint needs USD 1,752 million of EBITDA and USD 1,096 million of EBIT, within 2% of Q3 in both cases. In March the company still expected EBIT between USD -1.5 and 0.5 billion. The low end has since risen by USD 3.5 billion, and the company names a higher average freight rate as the main reason.

## Data and method

Actuals come from Hapag-Lloyd's 2026 quarterly and investor reports, guidance from the 2025 annual report and three ad hoc releases. Every input to the calculations is in `data/clean/inputs.csv` with its source.

Guidance covers the Group, while freight rate and volume exist only for the Liner Shipping segment. The model therefore projects Liner for Q4 and adds the small remainder of the Group at its Q3 level:

Liner result = volume × (freight rate + other revenue per TEU − cost per TEU)

| Assumption for Q4 | Value | Basis | Certainty |
|---|---|---|---|
| Average freight rate | USD 1,808/TEU, ±10% | Q3 actual, own range | Low |
| Transport volume | 3.4 million TEU | Q3 actual, rounded | Medium |
| Cost per TEU, before / after depreciation | USD 1,492 / 1,675 | Derived from Q3 | Medium |
| Other Liner revenue | USD 178/TEU | Derived from Q3 | Medium |
| Group result outside Liner, EBITDA / EBIT | USD 56 / 33 million | Q3 actual | High |

## Results

| Q4 freight rate | USD/TEU | FY EBITDA (USD bn) | FY EBIT (USD bn) | Against guidance |
|---|---|---|---|---|
| 10% below Q3 | 1,627 | 4.17 | 1.58 | Below |
| Same as Q3 | 1,808 | 4.78 | 2.19 | Within |
| 10% above Q3 | 1,989 | 5.40 | 2.81 | Above |

- **The range is narrow.** Full-year results stay within guidance for a Q4 rate between about USD 1,754 and 1,869 per TEU, or −3% to +3% against Q3.
- **The freight rate dominates.** Each 1% change moves Q4 EBITDA and EBIT by about USD 61 million.
- **The company appears to expect a Q4 close to Q3.** It published the range six weeks into the quarter, so it already knew part of the result.

## Main risks

**Q4 freight rate.** Spot rates point in different directions. Drewry's World Container Index rose 1% to USD 4,358 per 40ft container on 10 December, with Asia to Europe rising and Shanghai to Los Angeles falling. Spot indices are not Hapag-Lloyd's average rate, which also includes contract cargo and follows spot with a delay.

**Middle East.** The company reports that the conflict limits volume growth and raises transport costs. Transport expenses per TEU were 12% higher in Q3 than a year earlier, and bunker and emission costs per TEU 32% higher. A further rise would lower every scenario here.

**ZIM acquisition.** Guidance excludes any consolidation effect. Hapag-Lloyd expects regulatory approval in the first quarter of 2027, so the deal should not change 2026 operating results. The timing is uncertain: FreightWaves reported in October that Israel requires a new review of the revised proposal.

## Limits

- The ±10% cases are illustrations, not probabilities.
- Only the freight rate changes between scenarios. In practice volume, bunker prices and congestion costs move with it.
- All Liner costs are treated as variable per TEU. This matters little at 3.4 million TEU but would mislead for a large change in volume.
- Costs come from a single quarter, which included unusual port congestion.
- The analysis uses public data only. It is not investment advice.

## Check in March 2027

Hapag-Lloyd plans to publish its 2026 annual report in March 2027. I will then compare the reported figures with the flat-rate case: **EBITDA of USD 4.78 billion, EBIT of USD 2.19 billion, a Q4 freight rate of USD 1,808 per TEU and volume of 3.4 million TEU**. The result goes into this repository, including which assumption caused any miss.

## Sources

Hapag-Lloyd: [Annual Report 2025](https://www.hapag-lloyd.com/content/dam/website/downloads/ir/HLAG_FY_2025_EN.pdf), p. 41; [Financial Report 9M 2026](https://www.hapag-lloyd.com/content/dam/website/downloads/pdf/HLAG_9M_2026_EN.pdf), pp. 3, 17, 18, 36; [Investor Report 9M 2026](https://www.hapag-lloyd.com/content/dam/website/downloads/pdf/HLAG_Investor_Report_9M_2026.pdf), pp. 2, 3, 12. [Drewry World Container Index](https://www.drewry.co.uk/supply-chain-advisors/supply-chain-expertise/world-container-index-assessed-by-drewry), 10 December 2026. [FreightWaves](https://www.freightwaves.com/news/hapag-lloyds-zim-takeover-heads-for-reset-as-israel-requires-new-review), 5 October 2026.
