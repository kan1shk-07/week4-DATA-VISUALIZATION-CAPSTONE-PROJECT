# Power BI Dashboard Build Guide

Because Power BI `.pbix` files use Microsoft's proprietary binary format, they must be assembled and saved inside **Power BI Desktop**. Everything is pre-prepared in this folder so you can build the exact dashboard shown in `../images/09_powerbi_dashboard_preview.png` in about **10 minutes**.

## Step 1 — Load Clean Data
1. Open **Power BI Desktop** → **Get Data** → **Text/CSV**.
2. Select `powerbi/powerbi_sales_data.csv` and click **Transform Data** (Power Query).
3. Verify column types:
   - `Date` → Date
   - `Units Sold`, `Manufacturing Price`, `Sale Price`, `Gross Sales`, `Discounts`, `Sales`, `COGS`, `Profit`, `Unit COGS`, `Discount Rate %`, `Profit Margin %` → Decimal / Fixed Decimal Number
   - `Month Number`, `Year` → Whole Number
   - `Segment`, `Country`, `Product`, `Discount Band`, `Month Name`, `Year-Month`, `Quarter`, `Is Loss` → Text
4. Click **Close & Apply**.

## Step 2 — Apply Theme
1. Go to **View** → **Themes** dropdown → **Browse for themes**.
2. Select `powerbi/powerbi_theme.json`.

## Step 3 — Add DAX Measures
1. Open `powerbi/powerbi_dax_measures.dax`.
2. Right-click `powerbi_sales_data` → **New measure** and paste each formula (format `Total Net Sales`, `Total Profit`, `Total Discounts`, `Total Loss Amount` as Currency `$`; `Profit Margin %`, `Discount Rate %`, `Sales Share %` as Percentage `0.00%`).

## Step 4 — Build Page 1: Executive Sales Overview
- **Top Slicer Bar:** Dropdown slicers for `Year`, `Segment`, `Country`, `Product`, `Discount Band`.
- **Row 1 — KPI Cards (4 visuals):**
  1. `Total Net Sales` ($118.73M)
  2. `Total Profit` ($16.89M) + callout subtitle `Profit Margin %` (14.23%)
  3. `Total Units Sold` (1.13M)
  4. `Total Discounts` ($9.21M) + subtitle `Discount Rate %` (7.20%)
- **Row 2:**
  - *Line Chart (width 75%):* X-axis = `Year-Month`, Y-axis = `Total Net Sales` & `Total Profit`.
  - *Clustered Bar Chart (width 25%):* Y-axis = `Country`, X-axis = `Total Net Sales`.
- **Row 3:**
  - *Clustered Bar Chart (width 50%):* Y-axis = `Segment`, X-axis = `Total Profit`. Add conditional fill rule: `< 0` → Coral `#B85A4A`, `>= 0` → Sage `#4F8A6B` (highlights Enterprise **-$0.61M**).
  - *Clustered Bar Chart (width 25%):* Y-axis = `Product`, X-axis = `Total Net Sales`.
  - *Clustered Column Chart (width 25%):* X-axis = `Discount Band` (sort: None, Low, Medium, High), Y-axis = `Profit Margin %`.

## Step 5 — Optional Page 2: Discount & Loss Diagnostics
- **Matrix Table:** Rows = `Segment`, Columns = `Discount Band`, Values = `Total Net Sales`, `Total Profit`, `Profit Margin %`, `Loss-Making Orders`.
- **Scatter Chart:** X-axis = `Discount Rate %`, Y-axis = `Profit Margin %`, Legend = `Segment`, Details = `Product`.
- **Table:** Filter `Is Loss = "Loss"` to inspect all 58 Enterprise loss-making orders (-$777,321).

## Step 6 — Save & Submit
Save as `Week4_Capstone_Sales_Dashboard.pbix` inside `powerbi/` before submitting.
