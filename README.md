# Sales Analytics & Prediction — Week 4 Capstone Project

**Author:** Kanishkar M  
**Program:** Data Science & Predictive Analytics Internship (IBM SkillsBuild & AICTE / Bharath School)  
**Tools:** Python (`pandas`, `matplotlib`, `seaborn`, `scikit-learn`), Jupyter Notebook, Microsoft Excel (`openpyxl`), Power BI Desktop

---

## Project Overview

This repository completes all five deliverables for the **Week 4 Capstone Project** (`practice set.pdf`) using the Financial Sample dataset (**700 transactions**, **Sep 2013 – Dec 2014**, **$118.73M Net Sales**, **$16.89M Profit**):

| # | Deliverable | Status | File(s) |
| :-: | :--- | :---: | :--- |
| 1 | **Exploratory Data Analysis (EDA)** | ✅ Done | `notebooks/Week4_Capstone_EDA_and_Sales_Regression.ipynb`, `images/01–06*.png` |
| 2 | **Regression Model to Predict Sales** | ✅ Done | `notebooks/...ipynb`, `src/run_analysis.py`, `models/*.csv`, `images/07–08*.png` |
| 3 | **Power BI Dashboard** | 📦 Ready* | `powerbi/` (`powerbi_sales_data.csv`, `.dax`, `.json`, build guide) + `images/09_powerbi_dashboard_preview.png` |
| 4 | **Summary of Findings & Recommendations** | ✅ Done | `reports/Summary_of_Findings_and_Recommendations.md` |
| 5 | **Final Report (Excel, Notebook, Power BI)** | ✅ Done* | `reports/Week4_Capstone_Final_Report.xlsx`, `notebooks/...ipynb`, `powerbi/` |

> *Note on Power BI:* Native `.pbix` files are proprietary Microsoft binary files and cannot be generated outside Power BI Desktop. Follow `powerbi/PowerBI_Dashboard_Guide.md` to import the clean CSV, paste the DAX measures, apply the JSON theme, and save your `.pbix` in ~10 minutes.

---

## Headline Business Insights

- **Total Net Sales:** `$118,726,350.26` | **Total Profit:** `$16,893,702.26` (`14.23%` margin) | **Total Discounts:** `$9,205,248.24` (`7.20%` of gross)
- **Root Cause of Losses:** All **58 loss-making orders (`-$777,321`)** belong to **Enterprise** at Medium/High discounts. Enterprise only earns `$5/unit` before discounting (`$125` price vs. `$120` COGS).
- **Top Margin Segment:** **Channel Partners** (`73.13%` margin, `$1.32M` profit on just `$1.80M` sales).
- **Country Gap:** **USA** leads Net Sales (`$25.03M`) but trails margin (`11.97%`) due to the highest discount rate (`8.21%`) vs. Germany (`5.68%` discount, `15.66%` margin).
- **Top Product:** **Paseo** (`$33.01M` sales, `27.80%` share). **Amarilla** leads margin (`15.86%`).
- **Peak Months:** Oct 2013, Jun 2014, Oct 2014, and Dec 2014 each record **70 rows** (double the normal 35 rows/month).

---

## Sales Prediction Model Results (No Target Leakage)

Excluded exact accounting identities (`Gross Sales`, `Discounts`, `COGS`, `Profit`) and trained strictly on pre-sale inputs (`Segment`, `Country`, `Product`, `Discount Band`, `Units Sold`, `Manufacturing Price`, `Sale Price`, `Month Number`, `Year`) using an 80/20 split and **shuffled 5-fold cross-validation**:

| Model | Train R² | Test R² | CV R² Mean | CV R² Std | Test MAE ($) | Test RMSE ($) | Test MAPE (%) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Gradient Boosting** | **0.9999** | **0.9872** | **0.9941** | **0.0039** | **$7,847.83** | **$26,630.14** | **5.46%** |
| Random Forest | 0.9989 | 0.9832 | 0.9903 | 0.0046 | $11,171.58 | $30,458.90 | 5.69% |
| Decision Tree | 1.0000 | 0.9847 | 0.9839 | 0.0091 | $10,308.84 | $29,135.38 | 5.10% |
| Ridge Regression | 0.8084 | 0.7645 | 0.7855 | 0.0238 | $82,767.73 | $114,193.31 | 406.57% |
| Linear Regression | 0.8084 | 0.7643 | 0.7851 | 0.0239 | $82,876.54 | $114,244.40 | 408.89% |

**Top Drivers (Gradient Boosting):** `Sale Price` (`60.76%`), `Units Sold` (`33.96%`), `Segment: Enterprise` (`4.77%`).

---

## Visual Preview

### Segment Profitability & Discount Impact
![Segment Performance](images/01_sales_profit_by_segment.png)
![Discount Impact](images/04_discount_band_impact.png)

### Regression Modeling & Power BI Dashboard Mockup
![Model Comparison](images/07_model_comparison_and_actual_vs_pred.png)
![Power BI Mockup](images/09_powerbi_dashboard_preview.png)

---

## Repository Structure

```text
week4-capstone-sales-analytics/
├── README.md
├── requirements.txt
├── data/
│   ├── Sample_data_raw.csv                 # Original 16-column dataset as CSV
│   └── sales_data_cleaned.csv              # Cleaned dataset + derived KPIs
├── notebooks/
│   └── Week4_Capstone_EDA_and_Sales_Regression.ipynb   # Executed notebook (outputs & plots embedded)
├── src/
│   └── run_analysis.py                     # Standalone reproducible script
├── models/
│   ├── regression_model_comparison.csv
│   ├── feature_importance.csv
│   └── sales_test_predictions.csv
├── images/                                 # 9 high-resolution EDA, ML & mockup visuals
├── reports/
│   ├── Week4_Capstone_Final_Report.xlsx    # 6-tab Excel workbook w/ live formulas & charts
│   └── Summary_of_Findings_and_Recommendations.md
└── powerbi/
    ├── powerbi_sales_data.csv
    ├── powerbi_dax_measures.dax
    ├── powerbi_theme.json
    └── PowerBI_Dashboard_Guide.md
```

## How to Run Locally

```bash
pip install -r requirements.txt
python src/run_analysis.py
jupyter notebook notebooks/Week4_Capstone_EDA_and_Sales_Regression.ipynb
```
