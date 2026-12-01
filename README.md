# Iowa tequila: Business questions and planning decisions

## Final week: What else moved in July?

[June and July bottle counts for all nine spirits groups](june-july-spirits-orders.csv) · [Python calculation](compare_june_july_orders.py) · [Tequila product-by-month data](premium-review/Price_Review_Product_Month.csv)

From the repository root, run `python compare_june_july_orders.py "path/to/source.zip"` with the original Iowa dataset. The script uses the same category mapping as the Power BI market review and prints the table as CSV. Percent change is 100 × (July − June) / June. Counts measure retailer orders across bottle sizes. The higher-priced tequila and Patrón calculations are in section 10 of the [GitHub notebook](premium-review/iowa-tequila-july-planning.ipynb).

## New: Did higher-priced tequila hold up better?

The follow-up examines fixed price groups, product concentration and comparable-store cohorts before recommending a forecast change.

- [Five-page executive Power BI report](premium-review/Iowa_Tequila_Executive_Review.pdf)
- [Definitions, APA references, editable Power BI project and reproducible notebook](premium-review/)
- [Run the analysis on Kaggle](https://www.kaggle.com/code/robbypacheco/iowa-tequila-july-orders-and-a-planning-question)

Higher-priced bottles fell 22.7%, versus 7.7% for the lower-priced group. The $25-per-750-mL cutoff is an exploratory Iowa purchase-price proxy, not an official DISCUS tier. Retailer purchases cannot establish consumer trading down. Review the drivers before making a broad forecast adjustment.

---

# Iowa Tequila Market Entry | 2021

**Iowa retailers bought 9.7% fewer tequila bottles in July 2021 than in June, even with the Fourth of July on the calendar.**

June recorded 153,193 bottles; July recorded 138,302. Did retailers place their holiday orders earlier? The monthly data raises that question but cannot answer it. I would check weekly orders, store checkout sales, and inventory before changing a forecast.

In this historical portfolio case, I take the role of a demand forecast analyst evaluating a retail pilot for a fictional tequila supplier at year-end 2021. I use public retailer purchase records to size the category, compare bottle quantities with purchase dollars, and identify stores for buyer conversations. The analysis does not describe current market conditions or establish recurring seasonality.

## Explore the portfolio report

- [Power BI report with the saved snapshot](Iowa%20Tequila%20Market%20Entry%20Portfolio.pbix)
- [Editable Power BI project bundle](PowerBI-Project.zip) — extract the ZIP and keep the PBIP beside its matching `.Report` and `.SemanticModel` folders.
- [Case study, account criteria, and limitations](Market%20Entry%20Case%20Study.md)
- [Monthly aggregates and category mapping](Iowa_Market_Entry_2021.json)
- [Source aggregation code](build_market_data.py) and [Power BI project builder](build_market_report.py)

Tequila represented **$34,584,491.25**, or **8.08%**, of the **$428,123,535.40** in recorded 2021 spirits purchases. Its **1,616,872 bottles** include different bottle sizes. Dollar share measures purchase value; bottle counts measure units and are not equivalent to liters.

## Why I present the data this way

I start with the July observation because it connects a visible change to a planning decision. The overview establishes category scale, then pairs monthly bottles with wholesale dollars to distinguish unit movement from value movement. Different bottle sizes, product mix, and prices can affect that relationship. The two axes have different units; line height and bar height should not be compared directly.

The second page shows the retailer screen and the information I would request before committing inventory. A store buying less tequila than the statewide dollar mix is a candidate for investigation; that difference does not prove unmet demand or predict supplier revenue.

## How the headline is calculated

```text
Month-over-month bottle change = (July bottles - June bottles) / June bottles
                              = (138,302 - 153,193) / 153,193
                              = -9.7204%, rounded to -9.7%
```

The denominator is June because it is the comparison baseline. These are calendar-month purchase totals, not daily purchase rates. They measure retailer purchases from the state, not consumer checkout sales. Earlier holiday ordering is a hypothesis, not a measured cause.

## Reproduce the portfolio snapshot

Download the source ZIP from the [Kaggle dataset](https://www.kaggle.com/datasets/gabrielramos87/iowa-sales-liquor-jan-2021jan-2022). Run from this project folder using Python 3; the scripts use its standard library.

```text
python build_market_data.py "Iowa Liquor Sales (Jan 2021-Jan 2022).csv.zip" Iowa_Market_Entry_2021.json
python build_market_report.py
```

The first command filters to 2021, groups categories, and aggregates months and stores. The second writes the portfolio PBIP and its report/model folders; it does not create or update the PBIX. Open the PBIP in Power BI Desktop and save/export the PBIX separately after checking the report. Rebuilding replaces generated project definitions, so preserve manual report edits first.

The portfolio model embeds aggregate tables through Power Query M. Its chart measures sum those tables. Headline cards, quarter comparisons, and account text are generated by Python as fixed text; they do not recalculate when a chart is selected. This is a documented historical snapshot, not a live forecasting model. Updating the source requires rebuilding and checking the report.

## About the analyst

In 2009, I visited Amatitán and Arandas in Jalisco, Mexico, and tried my hand at harvesting agave. Fourteen years as a floor sommelier and wine director gave me a practical interest in how people choose drinks and how buyers shape an assortment. This project connects that experience with my ongoing practice in demand planning, forecasting, and business intelligence.

I use AI tools, including Codex, to help build working versions of the analysis and report. I work through the numbers, assumptions, and limitations before treating them as a basis for a decision.

If you lead sales, manage a category, or buy for a retailer, what would you want this report to show before deciding where to pitch or test a tequila brand? What knowledge from your accounts would you bring into the analysis?

## Data source and attribution

Source: Gabriel Ramos, *Updated Iowa Liquor Sales*, Kaggle, CC BY 4.0. This project filters, groups, and aggregates the source records. [Kaggle dataset](https://www.kaggle.com/datasets/gabrielramos87/iowa-sales-liquor-jan-2021jan-2022) · [State of Iowa source description](https://data.iowa.gov/catalog/dataset/1258) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

The original dataset attribution applies to the data; it does not establish a separate software license for this repository's code.
