import yfinance as yf
import pandas as pd
import nbformat
from nbformat.v4 import new_notebook, new_code_cell, new_markdown_cell
from fx_model import calculate_hedging_strategies, fetch_aud_usd_history

# Step 1: Pull FX Data using existing function
fx_data = fetch_aud_usd_history(period="6mo", interval="1d")

# Step 2: Calculate all hedging strategies
amount_usd = 1_000_000
results_df = calculate_hedging_strategies(
    amount_usd=amount_usd,
    fx_rates_df=fx_data,
    forward_rate=0.70,  # Forward contract rate
    option_strike=0.70  # Put option strike
)

# Save CSV for reference
results_df.to_csv("outputs/hedging_comparison.csv", index=False)

# Step 3: Create Notebook Content
nb = new_notebook()

nb.cells = [
    new_markdown_cell("# 📊 FX Hedging Strategy Analysis\n\n*Generated Automatically*"),
    
    new_markdown_cell("""
## Overview
This analysis compares three FX hedging strategies for an Australian exporter earning USD revenue:
1. Unhedged (pure market exposure)
2. Forward Contract (fixed rate hedge)
3. Put Option (downside protection with upside potential)

Amount analyzed: USD $1,000,000
    """),
    
    new_code_cell("""
import pandas as pd
import matplotlib.pyplot as plt
plt.style.use('seaborn')
"""),
    
    new_code_cell("""
# Load the data
df = pd.read_csv('outputs/hedging_comparison.csv')
df['Date'] = pd.to_datetime(df['Date'])
df.head()
    """),
    
    new_code_cell("""
# Create comparison plots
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
    """),
    
    new_code_cell("""
# Display strategy summary statistics
print("Strategy Performance Summary:")
summary = df[["Unhedged P&L", "Forward P&L", "Option P&L"]].describe()
summary
    """),
    
    new_markdown_cell("""
## Key Observations
- The unhedged strategy shows the most volatility
- Forward contract provides stable but fixed revenue
- Put option strategy combines downside protection with upside potential
    """)
]

# Step 4: Save notebook to disk
with open("outputs/FX_Hedging_Report.ipynb", "w") as f:
    nbformat.write(nb, f)

print("Report generated successfully!")