
import pandas as pd


def analyze_year(data, year=2026):
    """
    Analyze a stock's historical performance
    for a selected calendar year.
    """

    # Make a copy so we don't accidentally modify
    # the original stock dataset.
    data = data.copy()

    # Calculate daily percentage returns.
    data["Daily_Return_%"] = (
        data["Close"].pct_change() * 100
    )

    # Keep only the requested calendar year.
    year_data = data.loc[data.index.year == year].copy()

    # Stop if no data exists for the selected year.
    if year_data.empty:
        raise ValueError(f"No data available for {year}")

    # Find the highest and lowest intraday prices.
    highest_price = year_data["High"].max()
    lowest_price = year_data["Low"].min()

    # Find the dates on which they occurred.
    highest_date = year_data["High"].idxmax()
    lowest_date = year_data["Low"].idxmin()

    # Find the session with the highest trading volume.
    highest_volume = year_data["Volume"].max()
    highest_volume_date = year_data["Volume"].idxmax()

    # Find the strongest positive and negative daily returns.
    best_day = year_data["Daily_Return_%"].idxmax()
    worst_day = year_data["Daily_Return_%"].idxmin()

    # Calculate monthly closing prices.
    monthly_close = year_data["Close"].resample("ME").last()

    # Calculate percentage change between month-end closes.
    monthly_returns = monthly_close.pct_change() * 100

    # Organize the results.
    results = {
        "highest_price": highest_price,
        "highest_date": highest_date,
        "lowest_price": lowest_price,
        "lowest_date": lowest_date,
        "highest_volume": highest_volume,
        "highest_volume_date": highest_volume_date,
        "best_day": best_day,
        "best_return": year_data.loc[best_day, "Daily_Return_%"],
        "worst_day": worst_day,
        "worst_return": year_data.loc[worst_day, "Daily_Return_%"],
        "monthly_returns": monthly_returns
    }

    return results
