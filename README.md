# MarketPulse-500

🚀 **Live Demo:** [MarketPulse-500](https://marketpulse-500-frxktc94zfsxg72jjaaqrt.streamlit.app/)


### NIFTY 500 Stock Analytics, Machine Learning & Model Research Platform

MarketPulse-500 is a Python-based stock market analytics and machine learning research project focused on historical data analysis of NIFTY 500 constituents. It combines market data collection, data cleaning, technical indicator engineering, PostgreSQL analytics, machine learning experimentation, walk-forward evaluation, and model explainability.

The project investigates whether technical indicators and historical price-volume patterns can help classify the five-trading-session direction of individual stocks.

**Important:** This is an experimental research and analytics platform, not a validated trading system or financial advisory product. The current models demonstrate weak predictive performance and should not be used to make trading decisions.

---

## 1. Project Objectives

- Collect and analyze historical market data for NIFTY 500 constituents.
- Build a structured stock analytics dataset.
- Perform data cleaning and exploratory analysis.
- Engineer technical indicators and price-volume features.
- Develop machine learning classification models.
- Evaluate models using chronological and walk-forward validation.
- Analyze feature importance, correlations, and model explanations.
- Compare alternative algorithms and feature configurations.
- Document limitations and identify opportunities for further research.

## 2. Key Features

- **Market data collection:** Historical OHLCV data retrieval using Yahoo Finance.
- **Data engineering:** Cleaning, validation, transformation, and feature generation.
- **SQL analytics:** PostgreSQL integration and analytical queries.
- **Technical indicators:** Moving-average relationships, RSI, MACD, volatility, and volume features.
- **Machine learning:** Logistic Regression, Random Forest, and XGBoost.
- **Temporal evaluation:** Chronological train-validation-test splitting and expanding walk-forward evaluation.
- **Model explainability:** Native XGBoost importance, permutation importance, and SHAP.
- **Research experiments:** Feature reduction, correlation analysis, and alternative model comparisons.
- **Dashboard:** Streamlit-based stock analytics interface.

## 3. Technology Stack

| Area | Technologies |
|---|---|
| Programming | Python |
| Data manipulation | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn, Plotly |
| Machine learning | Scikit-learn, XGBoost |
| Explainability | SHAP |
| Data collection | yfinance |
| Database | PostgreSQL, SQLAlchemy |
| Database driver | psycopg2-binary |
| Dashboard | Streamlit |
| API framework dependency | FastAPI, Uvicorn |
| Development | Jupyter Notebook |
| Testing | Pytest |
| Configuration | python-dotenv |
| Version control | Git, GitHub |

## 4. Project Architecture

The project follows a sequential data and research workflow:

```text
NIFTY 500 Stock Universe
          |
          v
Historical Market Data Collection
          |
          v
Data Validation and Cleaning
          |
          v
Exploratory Data Analysis
          |
          v
Technical Feature Engineering
          |
          v
Chronological Dataset Preparation
          |
          v
Machine Learning Models
          |
          v
Model Evaluation
          |
          v
Walk-Forward Validation
          |
          v
Advanced Model Research
          |
          v
Feature Importance and SHAP
```

PostgreSQL analytics and the Streamlit dashboard provide additional data exploration capabilities.

## 5. Repository Structure

```text
MarketPulse-500/
|
|-- dashboard/
|   |-- app.py
|   |-- components/
|   |-- styles/
|
|-- data/
|   |-- raw/
|   |   |-- historical/
|   |-- processed/
|
|-- docs/
|
|-- models/
|   |-- model_features.json
|   |-- xgboost_tuned_model.pkl
|
|-- notebooks/
|   |-- 01_data_understanding.ipynb
|   |-- 02_data_cleaning.ipynb
|   |-- 03_historical_data_collection.ipynb
|   |-- 04_feature_engineering.ipynb
|   |-- 05_walk_forward_evaluation.ipynb
|   |-- 06_Advanced_Model_Research_and_feature_importance_analysis.ipynb
|
|-- reports/
|
|-- sql/
|   |-- schema.sql
|   |-- queries.sql
|
|-- src/
|
|-- tests/
|
|-- .gitignore
|-- requirements.txt
|-- README.md
```

Large generated datasets are excluded from the repository to keep it manageable. They can be regenerated through the data collection and feature engineering workflow.

## 6. Dataset and Data Collection

The project uses historical market data for the current NIFTY 500 constituent universe.

### Historical dataset

| Attribute | Value |
|---|---:|
| Current constituent universe | 501 records |
| Validated historical stock files | 426 |
| Combined historical observations | 526,459 |
| Dataset columns | 7 |
| Historical coverage | December 2021 â€“ December 2026 |
| Missing values after validation | 0 |
| Duplicate stock-date records | 0 |

Historical OHLC prices were retrieved using Yahoo Finance with adjusted prices enabled.

Three stocks with inadequate historical coverage were excluded from the validated historical dataset.

**Data limitation:** The historical dataset uses the current constituent universe rather than historical point-in-time NIFTY 500 membership. This introduces survivorship bias and means the dataset does not represent the exact historical index composition.

The market data source is Yahoo Finance, not an official exchange data feed.

## 7. Data Cleaning and Feature Engineering

The project performs:

- Data type conversion and date normalization.
- Missing-value and duplicate checks.
- Stock-wise chronological sorting.
- Invalid observation handling.
- Technical indicator calculation.
- Target construction.
- Chronological dataset splitting.

### Engineered model features

Nine features were selected for the original XGBoost model:

| Feature | Description |
|---|---|
| `daily_return` | Daily percentage price return |
| `price_vs_sma_5` | Price relationship with five-day moving average |
| `price_vs_sma_20` | Price relationship with twenty-day moving average |
| `rsi_14` | Fourteen-period Relative Strength Index |
| `macd_pct` | MACD normalized by price |
| `macd_signal_pct` | MACD signal normalized by price |
| `macd_histogram_pct` | MACD histogram normalized by price |
| `volatility_10` | Ten-period rolling return volatility |
| `log_volume_ratio_20` | Log-transformed volume ratio relative to prior rolling median volume |

The engineered dataset contains:

- 516,235 observations.
- 27 columns, including metadata, target, and engineered features.
- Nine original model input features.

### Prediction target

The classification target is based on the stock's closing price five trading sessions into the future.

- Class 1: Future closing price is greater than the current closing price.
- Class 0: Future closing price is less than or equal to the current closing price.

The final five observations for each stock are excluded because their five-session future closing prices are unavailable.

## 8. Machine Learning Methodology

Three primary algorithms were evaluated:

1. Logistic Regression
2. Random Forest
3. XGBoost

XGBoost was further tuned using a chronological training-validation workflow.

### Temporal data splitting

The original dataset was divided chronologically:

| Dataset | Observations |
|---|---:|
| Training | 359,097 |
| Validation after purging | 75,346 |
| Test | 77,532 |

A five-session purge was applied at temporal split boundaries to reduce overlap between training target horizons and subsequent evaluation periods.

The original test period was kept separate from the initial model-tuning process.

### Tuned XGBoost configuration

The reference model used:

- 500 maximum estimators.
- Maximum tree depth of 3.
- Learning rate of 0.03.
- Minimum child weight of 10.
- Subsample of 0.8.
- Column sampling of 0.8.
- L1 regularization of 1.
- L2 regularization of 10.
- Early stopping with 30 rounds.

The best iteration was 83.

## 9. Model Evaluation

### Original test-set results

| Metric | XGBoost |
|---|---:|
| Accuracy | 0.4969 |
| Precision | 0.4832 |
| Recall | 0.6125 |
| F1-score | 0.5403 |
| ROC-AUC | 0.5028 |

### Baseline comparison

| Model | Test Accuracy |
|---|---:|
| XGBoost | 0.4969 |
| Always predict Class 0 | 0.5174 |
| Always predict Class 1 | 0.4826 |

The XGBoost model underperformed the constant Class 0 baseline.

Its ROC-AUC of 0.5028 indicates discrimination close to random classification.

**Interpretation:** The initial model did not demonstrate meaningful predictive advantage over a simple baseline.

## 10. Walk-Forward Evaluation

An expanding-window walk-forward evaluation was conducted to examine temporal stability.

Four sequential evaluation windows were used. Each window trained on historical observations preceding its evaluation period, with five-session target-horizon purging.

### Walk-forward results

| Window | Accuracy | ROC-AUC |
|---|---:|---:|
| W1 | 0.5066 | 0.5263 |
| W2 | 0.5030 | 0.5199 |
| W3 | 0.4893 | 0.4868 |
| W4 | 0.5377 | 0.5458 |
| **Pooled** | **0.5091** | **0.5199** |

### Pooled baseline comparison

| Model | Accuracy |
|---|---:|
| Walk-forward XGBoost | 0.5091 |
| Always predict Class 0 | 0.5283 |
| Always predict Class 1 | 0.4717 |

The pooled walk-forward model underperformed the constant Class 0 baseline.

The results also show variation in performance across evaluation periods, indicating weak temporal stability.

## 11. Advanced Model Research

Notebook 6 investigates model behavior beyond standard accuracy metrics.

### Feature importance

The research includes:

- Native XGBoost feature importance.
- Permutation feature importance.
- Feature correlation analysis.
- SHAP global importance.
- SHAP individual prediction explanations.

### Alternative model comparison

Logistic Regression and Random Forest were compared with the tuned XGBoost model using validation data.

| Model | Accuracy | ROC-AUC |
|---|---:|---:|
| Logistic Regression | 0.5165 | 0.5245 |
| Random Forest | 0.5179 | 0.5200 |
| Tuned XGBoost | 0.5009 | 0.5222 |

None demonstrated strong predictive discrimination.

### Feature reduction experiments

Two reduced-feature XGBoost configurations were investigated.

| Experiment | Features | Accuracy | ROC-AUC |
|---|---:|---:|---:|
| Original XGBoost | 9 | 0.5009 | 0.5222 |
| Reduced XGBoost A | 7 | 0.4986 | 0.5227 |
| MACD-reduced XGBoost B | 7 | 0.4642 | 0.5179 |

The first reduced model produced a negligible ROC-AUC change. The second generated highly biased positive predictions.

The original nine-feature model was retained as the reference model.

### Research conclusion

The experiments provide useful insight into feature behavior, model limitations, and temporal performance. However, they do not establish a reliable stock-direction prediction system.

## 12. Installation and Setup

### Prerequisites

- Python 3.10 or compatible environment.
- Git.
- PostgreSQL (optional, for database analytics).
- A virtual environment.

### Clone the repository

```bash
git clone https://github.com/WanshikaGautam/MarketPulse-500.git
cd MarketPulse-500
```

### Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

The dependency file should include `shap` and `yfinance` because they are used by the research and historical data collection workflows.

### Start Jupyter Notebook

```bash
jupyter notebook
```

Open the `notebooks/` directory and execute the notebooks in numerical order.

## 13. Notebook Execution Order

| Notebook | Purpose |
|---|---|
| 01 | Initial stock universe and data understanding |
| 02 | Data cleaning and validation |
| 03 | Historical market data collection |
| 04 | Technical feature engineering and dataset preparation |
| 05 | Model evaluation and walk-forward validation |
| 06 | Advanced model research and feature importance analysis |

Some generated datasets and model artifacts are excluded from GitHub. Run the required earlier notebooks to regenerate them before executing downstream notebooks.

## 14. Database Analytics

The project includes PostgreSQL integration for structured stock data storage and SQL-based analytics.

Database components:

- `sql/schema.sql` â€” database table schema.
- `sql/queries.sql` â€” analytical SQL queries.
- `src/utils/db_connection.py` â€” database connection utility.
- `src/ingestion/load_to_postgress.py` â€” data loading utility.

Database credentials should be stored in a local `.env` file and must never be committed to GitHub.

Configure the environment variables expected by the database connection utility before running database operations.

## 15. Reports and Research Artifacts

The `reports/` directory contains exported CSV outputs from the research workflow, including:

- XGBoost feature importance.
- Permutation feature importance.
- Feature correlation pairs.
- SHAP global importance.
- SHAP individual explanations.
- Alternative model comparison.
- Feature reduction experiments.
- Market regime performance.
- Walk-forward evaluation metrics.
- Walk-forward baseline comparisons.
- Walk-forward predictions.

The reports support reproducibility and inspection of the experiments without requiring every notebook cell to be executed again.

## 16. Limitations

The project has several important limitations:

1. **Survivorship bias:** The historical dataset uses current NIFTY 500 constituents rather than historical index membership.
2. **Weak predictive performance:** The models do not consistently outperform simple classification baselines.
3. **Market regime approximation:** The market proxy is an equal-weighted average of available constituent returns, not the official NIFTY 500 index.
4. **Validation reuse:** Advanced experiments use validation data that was already involved in the original model-selection process.
5. **No transaction-cost modeling:** The target does not incorporate brokerage, slippage, taxes, or other trading costs.
6. **No portfolio-level evaluation:** The research does not establish profitability, risk-adjusted returns, or portfolio performance.
7. **Data source limitations:** Yahoo Finance data may contain availability, coverage, or historical adjustment limitations.

## 17. Future Improvements

Potential directions for further research include:

- Incorporating historical point-in-time index constituents.
- Adding broader market and sector-level indicators.
- Exploring regime-aware machine learning models.
- Improving probability calibration and classification thresholds.
- Conducting portfolio-level backtesting.
- Accounting for transaction costs and slippage.
- Evaluating models on a genuinely untouched future holdout period.
- Improving data pipeline automation and monitoring.
- Expanding automated testing and reproducibility.

## 18. Disclaimer

MarketPulse-500 is an educational and experimental machine learning research project.

It does not provide investment recommendations, guaranteed predictions, or financial advice. Historical performance and experimental model metrics do not guarantee future results.

---

## Author

**Wanshika Gautam**

B.Tech Computer Science and Engineering
Lovely Professional University

GitHub: [WanshikaGautam](https://github.com/WanshikaGautam)

Project Repository: [MarketPulse-500](https://github.com/WanshikaGautam/MarketPulse-500)