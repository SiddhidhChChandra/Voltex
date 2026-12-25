# ⚡ VOLTEX

**A multi-market stock intelligence platform for Indian and US markets, built with Python, data analytics, and machine learning.**

VOLTEX is an educational software project exploring how historical market data, statistical analysis, technical indicators, and machine learning can be combined into an interactive stock-market intelligence dashboard.

> **Project status:** Active development. The local Streamlit dashboard has Market Overview and an initial Market Insights page. A five-year daily historical dataset for RELIANCE.NS has been downloaded and inspected in a Jupyter notebook. Exploratory data analysis, feature engineering, and model training are the next steps.

---

## Vision

VOLTEX is growing from a market-data dashboard into a research and decision-support platform with three main areas:

1. **Market Overview** — stock selection, price information, historical charts, and trading volume.
2. **Market Insights** — historical highs and lows, monthly performance, volume analysis, returns, and statistical trends.
3. **Predictive Intelligence** — machine-learning-based estimates, model evaluation, explainability, and backtesting.

The project initially covers selected equities and indices from India and the United States.

## Current progress

### Completed
- [x] Public GitHub repository created.
- [x] Python virtual environment created and configured.
- [x] Core packages installed: NumPy, Pandas, Matplotlib, yfinance, and JupyterLab.
- [x] Dashboard packages installed: Streamlit and Plotly.
- [x] VS Code and Jupyter environment configured using the project `.venv` kernel.
- [x] Initial Streamlit dashboard launched locally.
- [x] Market Overview page with stock/market selection, price metrics, candlestick chart, volume chart, and historical data table.
- [x] Market Insights page connected to the historical analysis module for 2026 price extremes, highest-volume session, best/worst daily returns, and monthly returns.
- [x] Historical analysis module created at `src/historical_analysis.py`.
- [x] New ML dataset notebook created: `notebooks/02_stock_ml_dataset.ipynb`.
- [x] Five years of daily RELIANCE.NS data downloaded and initially inspected: **1,236 rows and 5 columns** (Open, High, Low, Close, Volume); all five columns had 1,236 non-null values in the initial inspection.

### Next steps
- [ ] Complete exploratory data analysis (EDA): missing values, duplicates, descriptive statistics, distributions, and correlations.
- [ ] Engineer returns, moving averages, RSI, MACD, and volatility features.
- [ ] Define a five-trading-session forward-return regression target.
- [ ] Prepare leakage-safe chronological train/validation/test splits.
- [ ] Establish a Linear Regression baseline.
- [ ] Compare Ridge, Lasso, Random Forest, and Gradient Boosting/XGBoost models.
- [ ] Evaluate using MAE, MSE, RMSE, and R², with time-series-aware validation.
- [ ] Add backtesting, transaction-cost assumptions, and model explainability.
- [ ] Expand the pipeline to additional stocks and integrate model outputs into Predictive Intelligence.

**Status note:** The dataset has been downloaded and inspected, but EDA, feature engineering, regression training, and predictive modelling have not yet been completed. The Predictive Intelligence page is currently a roadmap placeholder.

## Planned technology stack

| Technology | Intended role |
|---|---|
| Python | Core application and analysis language |
| Pandas, NumPy | Data processing and numerical analysis |
| yfinance | Historical market-data prototyping |
| Plotly | Interactive financial visualizations |
| Streamlit | Dashboard interface |
| JupyterLab | Exploration, experiments, and model development |
| scikit-learn | Classical machine-learning models |
| SHAP | Explainability for supported models |

## Project structure

```text
VOLTEX/
├── dashboard/
│   └── app.py
├── data/
│   ├── raw/
│   └── processed/
├── notebooks/
│   ├── 01_data_collection.ipynb
│   └── 02_stock_ml_dataset.ipynb
├── src/
│   └── historical_analysis.py
├── models/
├── test_env.py
├── .gitignore
├── LICENSE
└── README.md
```

The notebook outputs and downloaded dataset may remain local during development; generated data and model artifacts will be added to version control selectively. The structure may evolve as the application develops.

## Run locally

### 1. Clone the repository

```bash
git clone https://github.com/SiddhidhChChandra/Voltex.git
cd Voltex
```

### 2. Create and activate a virtual environment

**Windows PowerShell:**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, allow scripts for the current terminal process only:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
python -m pip install --upgrade pip
python -m pip install numpy pandas matplotlib yfinance jupyterlab streamlit plotly scikit-learn
```

### 4. Launch the dashboard

```powershell
python -m streamlit run dashboard/app.py
```

Streamlit will print a local URL, normally `http://localhost:8501`.

## Market-data and research notes

- The current data workflow uses Yahoo Finance data through `yfinance` for learning and prototyping.
- This is **not a guaranteed real-time exchange feed**. Data may be delayed, incomplete, adjusted, or subject to provider limitations.
- Stock prediction experiments will use time-ordered observations and chronologically later unseen data for evaluation.
- Features must use information available at the prediction time; future data leakage must be avoided.
- Backtests should account for transaction costs, slippage, and other practical constraints.
- Model outputs will be experimental estimates, not guaranteed buy/sell instructions or financial advice.

## Learning objectives

VOLTEX is also a hands-on learning project covering:

- Data collection, cleaning, and exploratory data analysis.
- Financial returns, volatility, and technical indicators.
- Feature engineering and time-series-aware validation.
- Regression and classification with classical ML.
- Model evaluation, backtesting, and explainable AI.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).

---

**Built as a learning and portfolio project.**