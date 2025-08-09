# fx_model.py

import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

def fetch_aud_usd_history(period="1y", interval="1d"):
    """
    Fetch historical AUD/USD exchange rates using yfinance.
    AUD/USD ticker is 'AUDUSD=X' on Yahoo Finance.
    """
    ticker = yf.Ticker("AUDUSD=X")
    data = ticker.history(period=period, interval=interval)
    data = data.reset_index()
    data["Date"] = pd.to_datetime(data["Date"]).dt.date
    return data[["Date", "Close"]].rename(columns={"Close": "AUD/USD Rate"})

def calculate_revenue_usd(amount_usd, fx_rates_df):
    """
    Convert fixed USD revenue to AUD using historical FX rates.
    """
    fx_rates_df["Revenue (AUD)"] = fx_rates_df["AUD/USD Rate"] * amount_usd
    return fx_rates_df

def plot_revenue(df):
    """
    Plot revenue in AUD over time.
    """
    plt.figure(figsize=(10, 5))
    plt.plot(df["Date"], df["Revenue (AUD)"], label="AUD Revenue")
    plt.xlabel("Date")
    plt.ylabel("Revenue (AUD)")
    plt.title("AUD Revenue from USD Exports (Unhedged)")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.show()


def calculate_hedging_strategies(amount_usd, fx_rates_df, forward_rate=None, option_strike=None):
    """
    Calculate revenue under different hedging strategies:
    1. Unhedged (exposed to market rates)
    2. Forward contract (fixed rate)
    3. Put option (downside protection with upside potential)

    Parameters:
    - amount_usd: Revenue amount in USD
    - fx_rates_df: DataFrame with FX rates
    - forward_rate: Fixed rate for forward contract
    - option_strike: Strike price for put option
    """
    # If forward rate not provided, use first day's rate
    if not forward_rate:
        forward_rate = fx_rates_df["AUD/USD Rate"].iloc[0]

    # If option strike not provided, use first day's rate
    if not option_strike:
        option_strike = fx_rates_df["AUD/USD Rate"].iloc[0]

    results_df = fx_rates_df.copy()

    # Unhedged strategy
    results_df["Unhedged (AUD)"] = results_df["AUD/USD Rate"] * amount_usd

    # Forward contract strategy
    results_df["Forward (AUD)"] = forward_rate * amount_usd

    # Put option strategy (protection below strike price)
    results_df["Option (AUD)"] = np.maximum(
        option_strike * amount_usd,  # Protected downside
        results_df["AUD/USD Rate"] * amount_usd  # Market upside
    )

    # Calculate daily P&L compared to day 1
    base_value = results_df["Unhedged (AUD)"].iloc[0]
    results_df["Unhedged P&L"] = results_df["Unhedged (AUD)"] - base_value
    results_df["Forward P&L"] = results_df["Forward (AUD)"] - base_value
    results_df["Option P&L"] = results_df["Option (AUD)"] - base_value

    return results_df

def plot_hedging_comparison(df):
    """
    Plot comparison of different hedging strategies.
    """
    plt.figure(figsize=(15, 10))

    # Plot 1: Revenue amounts
    plt.subplot(2, 1, 1)
    plt.plot(df["Date"], df["Unhedged (AUD)"], label="Unhedged")
    plt.plot(df["Date"], df["Forward (AUD)"], label="Forward Contract")
    plt.plot(df["Date"], df["Option (AUD)"], label="Put Option")
    plt.xlabel("Date")
    plt.ylabel("Revenue (AUD)")
    plt.title("AUD Revenue Under Different Hedging Strategies")
    plt.grid(True)
    plt.legend()

    # Plot 2: P&L comparison
    plt.subplot(2, 1, 2)
    plt.plot(df["Date"], df["Unhedged P&L"], label="Unhedged P&L")
    plt.plot(df["Date"], df["Forward P&L"], label="Forward P&L")
    plt.plot(df["Date"], df["Option P&L"], label="Option P&L")
    plt.xlabel("Date")
    plt.ylabel("P&L (AUD)")
    plt.title("Profit/Loss Comparison")
    plt.grid(True)
    plt.legend()

    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    # Fetch FX data
    fx_df = fetch_aud_usd_history(period="6mo", interval="1d")

    # Calculate hedging strategies
    results_df = calculate_hedging_strategies(
        amount_usd=1_000_000,
        fx_rates_df=fx_df,
        forward_rate=0.65,  # Example forward rate
        option_strike=0.65   # Example strike price
    )

    # Display summary statistics
    print("\nStrategy Summary:")
    print(results_df[["Unhedged P&L", "Forward P&L", "Option P&L"]].describe())

    # Plot results
    plot_hedging_comparison(results_df)