# Summary of Findings & Recommendations — Week 4 Capstone Project

**Dataset:** Financial Sample (`700` transactions across `5` segments, `5` countries, `6` products; **Sep 2013 – Dec 2014**)  
**Key Totals:** **$127.93M** Gross Sales · **$9.21M** Discounts (**7.20%**) · **$118.73M** Net Sales · **$101.83M** COGS · **$16.89M** Profit (**14.23%** margin) · **1,125,806** units sold.

---

## Key Findings

1. **Data Cleaning & Exact Accounting Identities**
   - Trimmed a leading space in column `' Sales'` → `'Sales'`.
   - Restored **53 `NaN` values** in `Discount Band` to `"None"` (verified every single one has `$0.00` discount).
   - Verified zero discrepancy across all 700 rows: `Gross Sales = Units Sold × Sale Price`, `Sales = Gross Sales − Discounts`, and `Profit = Sales − COGS`.

2. **All 58 Loss-Making Orders Come from One Root Cause: Enterprise Discounts**
   - **Enterprise** generated **$19.61M** in Net Sales (16.52% share) but posted a net loss of **-$614,545.63 (-3.13% margin)**.
   - Every single negative-profit row in the dataset (**58 out of 58**, totaling **-$777,321.25** loss) occurs in **Enterprise** under **Medium (25 orders, avg 6.76% discount)** or **High (33 orders, avg 12.39% discount)** bands.
   - *Why?* Enterprise sells at **$125/unit** with **$120/unit COGS**, leaving just **$5/unit (4.0%)** pre-discount margin—so any discount above ~4% turns unprofitable immediately.

3. **Huge Margin Spread Across Segments**
   - **Government:** $52.50M sales (44.22% share), $11.39M profit (**21.69%** margin) — core profit engine.
   - **Small Business:** $42.43M sales (35.74% share), $4.14M profit (**9.77%** margin).
   - **Channel Partners:** Only $1.80M sales (1.52% share), yet $1.32M profit (**73.13%** margin).
   - **Midmarket:** $2.38M sales (2.01% share), $0.66M profit (**27.71%** margin).

4. **USA Leads Sales, Trails Margin**
   - **USA** tops Net Sales (**$25.03M**, 21.08%) but ranks 4th in Profit (**$3.00M**, **11.97%** margin) because it gives the **highest average discount (8.21%)**.
   - **Germany** achieves the best margin (**15.66%**, $3.68M profit) with the **lowest discount rate (5.68%)**, while **France** generates the highest total profit (**$3.78M**, 15.53% margin).

5. **Product Mix & Discount Erosion**
   - **Paseo** leads revenue (**$33.01M**, 27.80% share, $4.80M profit).
   - **Amarilla** achieves the highest margin (**15.86%**), while **Velo** has the lowest (**12.64%**) alongside the highest product discount rate (**7.95%**).
   - Overall profit margin declines steeply across discount bands: **None (21.86%) → Low (17.87%) → Medium (14.39%) → High (9.07%)**.

6. **Seasonality & Reporting Caveats**
   - Four months carry **70 transaction rows** instead of the usual 35: **Oct 2013 ($9.30M)**, **Jun 2014 ($9.52M)**, **Oct 2014 ($12.38M)**, and **Dec 2014 ($12.00M)**.
   - **2013** covers only **4 months (Sep–Dec)** vs. **12 full months in 2014**, so raw annual totals ($26.42M vs. $92.31M) cannot be read as YoY growth.

7. **Sales Prediction Model Performance (No Target Leakage)**
   - Excluding `Gross Sales`, `Discounts`, `COGS`, and `Profit`, **Gradient Boosting Regressor** performed best (**Test R² = 0.9872**, **5-Fold CV R² = 0.9941 ± 0.0039**, Test MAE = **$7,847.83**, median |error| = **$1,408.09**, median % error = **3.63%**).
   - Tree ensembles dramatically beat **Linear Regression** (Test R² = **0.7643**, MAE = **$82,876.54**) because `Sale Price × Units Sold` is multiplicative rather than additive.

---

## Prioritized Recommendations

| Priority | Action | Expected Benefit |
| :--- | :--- | :--- |
| **High** | **Cap Enterprise discounts below 3–4% (Low band max)** or raise Enterprise list price above $125. | Eliminates up to **$777K** in loss-making orders and swings Enterprise from **-3.13%** to positive margin. |
| **High** | **Audit USA discounting approvals**; benchmark pricing governance against Germany (5.68% disc.) and France (6.62% disc.). | Closing even half the discount gap improves USA profitability materially on its $25.03M revenue base. |
| **Medium** | **Invest in Channel Partners (73.13% margin) & Midmarket (27.71% margin)** acquisition. | Expands profit dollars per revenue dollar far faster than high-volume, thin-margin deals. |
| **Medium** | **Protect Paseo inventory for Jun/Oct/Dec peaks; tighten Velo discount caps; promote Amarilla.** | Balances revenue volume with higher blended product margin. |
| **Low** | **Deploy Gradient Boosting for pre-deal revenue forecasting**; flag orders exceeding training max ($1.16M) for manual review. | Gives accurate non-leaking forecasts while guarding against tree-model ceiling extrapolation. |
