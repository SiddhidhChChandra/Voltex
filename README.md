# ⚡ VOLTEX

**A multi-market stock intelligence platform for Indian and US markets, built with Python, data analytics, and machine learning.**

VOLTEX is an educational software project exploring how historical market data, statistical analysis, technical indicators, and machine learning can be combined into an interactive stock-market intelligence dashboard.

> **Project status:** Early development. The local development environment is set up and the first Streamlit dashboard prototype has been launched. Historical analytics and predictive modelling are planned; they are not implemented yet.

---

## Vision

VOLTEX aims to grow from a market-data dashboard into a research and decision-support platform with three main areas:

1. **Market Overview** — stock selection, price information, historical charts, and trading volume.
2. **Market Insights** — historical highs and lows, monthly performance, volume analysis, returns, and statistical trends.
3. **Predictive Intelligence** — machine-learning-based estimates, model evaluation, explainability, and backtesting.

The project will initially cover selected equities and indices from India and the United States.

## Current progress

### Completed
- [x] Public GitHub repository created.
- [x] Python virtual environment created and activated.
- [x] Core packages installed: NumPy, Pandas, Matplotlib, yfinance, and JupyterLab.
- [x] Dashboard packages installed: Streamlit and Plotly.
- [x] VS Code and Jupyter environment configured.
- [x] Initial Streamlit dashboard prototype launched locally.
- [x] Initial dashboard layout and dark graphite / emerald-green visual direction established.

### In progress / next
- [ ] Finalize the project structure and commit the application files.
- [ ] Connect the dashboard to historical market data.
- [ ] Add a dedicated **Market Insights** section for historical statistics.
- [ ] Add technical indicators and statistical trend analysis.
- [ ] Build and evaluate machine-learning models.
- [ ] Add predictive assessments, backtesting, and SHAP explanations.

Features in the roadmap are plans, not claims about the current implementation.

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

## Planned project structure

```text
VOLTEX/
├── dashboard/
│   └── app.py
├── data/
│   ├── raw/
│   └── processed/
├── notebooks/
│   └── 01_data_collection.ipynb
├── src/
│   └── historical_analysis.py
├── models/
├── test_env.py
├── .gitignore
├── LICENSE
└── README.md
```

The structure and module names may evolve as the application develops.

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

If PowerShell blocks activation, you can allow scripts for the current terminal process only:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
python -m pip install --upgrade pip
python -m pip install numpy pandas matplotlib yfinance jupyterlab streamlit plotly
```

### 4. Launch the dashboard

Once the dashboard files are present locally:

```powershell
python -m streamlit run dashboard/app.py
```

Streamlit will print a local URL, normally `http://localhost:8501`.

## Market-data and research notes

- The initial data workflow uses Yahoo Finance data through `yfinance` for learning and prototyping.
- This is **not a guaranteed real-time exchange feed**. Data may be delayed, incomplete, adjusted, or subject to provider limitations.
- Historical observations will be used for descriptive analysis and carefully designed time-series experiments.
- Any future model must be evaluated on chronologically later, unseen data. Backtests should account for transaction costs, slippage, and other practical constraints.
- Model outputs will be experimental estimates, not guaranteed buy/sell instructions or financial advice.

## Learning objectives

VOLTEX is also a hands-on learning project covering:

- Data collection, cleaning, and exploratory data analysis.
- Financial returns, volatility, and technical indicators.
- Feature engineering and time-series-aware validation.
- Classification and regression with classical ML.
- Model evaluation, backtesting, and explainable AI.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).

---

**Built as a learning and portfolio project.**