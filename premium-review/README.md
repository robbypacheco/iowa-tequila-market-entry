# Iowa tequila: From question to planning decision

[Read the five-page executive report](Iowa_Tequila_Executive_Review.pdf) · [Download the editable Power BI project](PowerBI-Premium-Review.zip)

## 10. Follow-up: Did premium tequila hold up better?

A participant in my network asked this question. Before measuring it, a team needs an agreed definition of premium: purpose, price basis, unit, formula, owner and exclusions (Neely et al., 1997).

**Working definition:** higher priced means at least $25 per 750 mL, using each item-number/bottle-size combination's positive January–June recorded purchase dollars divided by bottles, multiplied by 750/bottle mL. The classification stays fixed for June and July. No baseline is kept separate. This is an exploratory proxy, not an approved premium classification or a DISCUS tier. Price positioning and agave composition are different attributes.

DISCUS (2022, p. 8) reports tequila/mezcal tiers using supplier revenue per nine liters. Iowa retailer purchase prices use a different transaction basis; dividing a DISCUS threshold by 12 does not make it an Iowa retail price rule.

**Leadership read:** higher-priced purchases declined more sharply, with the decline concentrated in specific products. Investigate weekly orders, inventory, availability, POS and promotions before making a broad forecast adjustment. These are historical retailer purchases, not consumer checkout sales.
### Interpretation and planning handoff

Higher-priced bottles declined 22.7%, versus 7.7% for the lower-priced group. Patron Silver 750 mL accounted for 83% of the higher-priced group's net decline. The gap persists among the 1,093 stores purchasing tequila in both months. Restricting further to store/item/size combinations purchased in both months changes the comparison to -8.9% versus +8.4%; this selected cohort excludes intermittent purchases and must not be treated as a causal estimate.

Planning should review weekly replenishment; Sales should add account and promotion context; Supply should check availability. No conclusion about consumer trading down is justified without POS and inventory evidence. The unclassified 2,614 July bottles remain in the overall total. Cutoffs of $20 and $30 preserve the direction of the price-group comparison. One year cannot establish recurring seasonality.

[Five-page executive Power BI report and editable project](https://github.com/robbypacheco/iowa-tequila-market-entry/tree/main/premium-review). The PDF leads with the business decision; definitions, methodology and references support it. This is a personal public-data portfolio exercise, not an employer forecast or certified enterprise model.

### References

Distilled Spirits Council of the United States. (2022, February 3). *Annual economic briefing: Support tables–2021*. https://distilledspirits.org/wp-content/uploads/2022/02/Economic-Briefing-Support-Tables-2021-1.pdf

Neely, A., Richards, H., Mills, J., Platts, K., & Bourne, M. (1997). Designing performance measures: A structured approach. *International Journal of Operations & Production Management, 17*(11), 1131–1152. https://doi.org/10.1108/01443579710177888

Microsoft. (2024, December 30). *Power BI usage scenarios: Managed self-service BI*. Microsoft Learn. https://learn.microsoft.com/en-us/power-bi/guidance/powerbi-implementation-planning-usage-scenario-managed-self-service-bi

Ramos, G. (n.d.). *Updated Iowa liquor sales* [Data set]. Kaggle. https://www.kaggle.com/datasets/gabrielramos87/iowa-sales-liquor-jan-2021jan-2022


## Reproduce

Run the included notebook with the Ramos dataset attached on Kaggle, or set `IOWA_INPUT` to the downloaded source CSV/ZIP locally. Run every cell in order; the notebook checks the source snapshot and recalculates the price groups and cohort diagnostics from transactions. Requires Python, pandas, matplotlib and Jupyter. The CSV is the report's product/month aggregate, not the raw source. Unzip the Power BI bundle and open the PBIP with its Report and SemanticModel folders alongside it. The model contains a fixed public-data snapshot, not a live refresh connection.
