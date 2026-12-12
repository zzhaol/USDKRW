# USD/KRW Direction Forecast: Will the Won Be Higher or Lower in 6 Months?

Predict the direction of USD/KRW 6 months (and 1 year) ahead with machine learning, to help travellers decide when to exchange money.

Course project: IEE3593 (team project). Full report: [`IEE3593_FinalReport.pdf`](IEE3593_FinalReport.pdf).

## Question

Will USD/KRW be **higher** (won weaker) or **lower** (won stronger) in 6 months?
This is a binary classification: `1` = USD/KRW higher in 126 trading days, `0` = lower.

## Data

`XAU BTC Silver SP500 dataset.csv`: daily data, Jan 2008 to Jan 2025, 4,353 rows.

| Group | Columns |
|---|---|
| FX and Korea | USD/KRW, KOSPI |
| Commodities | Gold, Silver, Oil |
| US markets and macro | USD Index, S&P 500, Fed funds rate, 10Y Treasury yield, CPI, unemployment |
| Crypto | Bitcoin |

## Method

1. **Features**: daily returns, lags (1, 5, 20, 60 days), rolling mean and volatility (20, 60, 120 days), distance from the 60-day moving average, calendar features.
2. **Split**: time-ordered 80% train / 20% test, `TimeSeriesSplit` cross-validation for tuning.
3. **Classifiers**: logistic regression, decision tree, random forest, gradient boosting.
4. **Regression (stage 2)**: linear regression, random forest and gradient boosting for the 6-month-ahead USD/KRW level.

## Results (test set, 6-month direction)

| Model | Accuracy | F1 |
|---|---|---|
| **Logistic regression** | **0.759** | **0.674** |
| Random forest | 0.753 | 0.670 |
| Gradient boosting | 0.708 | 0.568 |
| Decision tree | 0.531 | 0.398 |

The 1-year direction models are close to a coin flip (accuracy 0.45-0.59). This agrees with the Meese-Rogoff result: FX rates are hard to predict, and the longer horizon is harder.

## Known issues

- **USD/KRW and KOSPI columns do not match market data after about 2014.** For example, the file shows USD/KRW at about 1,127 on 9 Jan 2025, but the market rate was about 1,450. The file never goes above 1,263 after 2010, but USD/KRW was above 1,400 in late 2022. Gold and S&P 500 look correct. These 2 columns should be rebuilt from a clean source (for example FRED `DEXKOUS` and Yahoo `^KS11`), and the results above will change.
- **Train/test overlap**: the 6-month label of the last ~126 training days uses prices from the test period. A gap of 126 days between train and test (and `TimeSeriesSplit(gap=126)`) would remove this leak.
- Monthly macro data (CPI, unemployment) is used on its reference date, not on its release date.

## Code fixes in this version

- The chart cell overwrote `df`, so the feature step failed (`KeyError: 'Unnamed: 0'`). The chart now uses `df_plot`.
- Removed `penalty=['l2']` from the logistic regression grid. scikit-learn 1.10 removed this parameter, and L2 is the default.
- Translated code comments to English.

## How to run

```bash
pip install -r requirements.txt
jupyter notebook Project_Code.ipynb
```

Keep the CSV file in the same folder as the notebook. The full run takes about 3 minutes.

## Files

| File | Content |
|---|---|
| `Project_Code.ipynb` | Full analysis with outputs |
| `XAU BTC Silver SP500 dataset.csv` | Dataset |
| `IEE3593_FinalReport.pdf` | Final report |
| `requirements.txt` | Python packages |
