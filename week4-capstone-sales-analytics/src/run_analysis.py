"""
Week 4 Capstone Project - Reproducible EDA & Sales Regression Pipeline
Run from repository root:  python src/run_analysis.py
"""
import os
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split, KFold, cross_val_score
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


def load_and_clean(path="data/Sample_data_raw.csv"):
    df = pd.read_csv(path, keep_default_na=False)
    df.columns = df.columns.str.strip()
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].str.strip()
    df["Date"] = pd.to_datetime(df["Date"])
    df["Discount Band"] = df["Discount Band"].replace({"": "None"})
    df["Unit COGS"] = (df["COGS"] / df["Units Sold"]).round(2)
    df["Discount Rate %"] = np.where(
        df["Gross Sales"] > 0, df["Discounts"] / df["Gross Sales"] * 100, 0.0
    ).round(2)
    df["Profit Margin %"] = np.where(
        df["Sales"] > 0, df["Profit"] / df["Sales"] * 100, 0.0
    ).round(2)
    df["Year-Month"] = df["Date"].dt.strftime("%Y-%m")
    return df


def train_and_evaluate(df):
    feature_cols = [
        "Segment", "Country", "Product", "Discount Band",
        "Units Sold", "Manufacturing Price", "Sale Price", "Month Number", "Year"
    ]
    cat_cols = ["Segment", "Country", "Product", "Discount Band"]
    num_cols = ["Units Sold", "Manufacturing Price", "Sale Price", "Month Number", "Year"]

    X, y = df[feature_cols], df["Sales"]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    kf = KFold(n_splits=5, shuffle=True, random_state=42)

    preprocessor = ColumnTransformer([
        ("num", StandardScaler(), num_cols),
        ("cat", OneHotEncoder(drop="first", handle_unknown="ignore", sparse_output=False), cat_cols),
    ])

    models = {
        "Gradient Boosting": GradientBoostingRegressor(n_estimators=200, learning_rate=0.1, max_depth=4, random_state=42),
        "Random Forest": RandomForestRegressor(n_estimators=200, random_state=42, n_jobs=-1),
        "Decision Tree": DecisionTreeRegressor(max_depth=10, random_state=42),
        "Ridge Regression": Ridge(alpha=1.0),
        "Linear Regression": LinearRegression(),
    }

    rows = []
    for name, est in models.items():
        pipe = Pipeline([("prep", preprocessor), ("model", est)])
        pipe.fit(X_train, y_train)
        pred = pipe.predict(X_test)
        cv_r2 = cross_val_score(pipe, X, y, cv=kf, scoring="r2")
        cv_mae = -cross_val_score(pipe, X, y, cv=kf, scoring="neg_mean_absolute_error")
        rows.append({
            "Model": name,
            "Train R2": round(r2_score(y_train, pipe.predict(X_train)), 4),
            "Test R2": round(r2_score(y_test, pred), 4),
            "CV R2 Mean": round(cv_r2.mean(), 4),
            "CV R2 Std": round(cv_r2.std(), 4),
            "Test MAE ($)": round(mean_absolute_error(y_test, pred), 2),
            "Test RMSE ($)": round(np.sqrt(mean_squared_error(y_test, pred)), 2),
            "CV MAE ($)": round(cv_mae.mean(), 2),
            "Test MAPE (%)": round(np.mean(np.abs((y_test - pred) / y_test)) * 100, 2),
        })

    return pd.DataFrame(rows).sort_values("CV R2 Mean", ascending=False)


def main():
    os.makedirs("models", exist_ok=True)
    df = load_and_clean()
    print(f"Loaded {len(df)} cleaned rows | Total Sales: ${df['Sales'].sum():,.2f} | Total Profit: ${df['Profit'].sum():,.2f}")
    results = train_and_evaluate(df)
    print("\nRegression Model Comparison:")
    print(results.to_string(index=False))
    results.to_csv("models/regression_model_comparison.csv", index=False)


if __name__ == "__main__":
    main()
