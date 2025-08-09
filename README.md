# FX Hedging Tool (AUD/USD)

This project models the currency exposure of an Australian exporter earning USD revenue and explores how FX forwards and options can hedge against AUD/USD volatility.

## Features

-   **Real-time FX Data**: Fetches current AUD/USD exchange rates using Yahoo Finance API
-   **Multiple Hedging Strategies**:
    -   Unhedged (pure market exposure)
    -   Forward Contract (fixed rate hedge)
    -   Put Option (downside protection with upside potential)
-   **Automated Analysis**: Generates comprehensive Jupyter notebook reports
-   **Performance Metrics**: Tracks P&L and revenue impacts across strategies

## Project Structure

```
fx-hedging/
├── scripts/
│   ├── fx_model.py         # Core hedging calculations
│   └── generate_report.py  # Report generation logic
├── outputs/
│   ├── hedging_comparison.csv     # Strategy comparison data
│   └── FX_Hedging_Report.ipynb    # Generated analysis report
└── README.md
```

## Setup & Installation

1. Install required packages:

```bash
pip install pandas numpy matplotlib yfinance jupyter nbformat
```

2. Create required directories:

```bash
mkdir -p outputs
```

## Usage

### Running the Analysis

1. Generate a new analysis report:

```bash
python scripts/generate_report.py
```

2. View the report in Jupyter:

```bash
jupyter notebook outputs/FX_Hedging_Report.ipynb
```

### Customizing Analysis

Modify parameters in `scripts/generate_report.py`:

-   Change USD amount (`amount_usd`)
-   Adjust forward rate (`forward_rate`)
-   Set different option strike (`option_strike`)
-   Update analysis period (`period`)

## Output Examples

-   Historical AUD/USD exchange rates
-   Revenue comparison under different strategies
-   P&L analysis and performance metrics
-   Visual comparisons via matplotlib charts

## Dependencies

-   pandas: Data manipulation
-   yfinance: FX data retrieval
-   matplotlib: Visualization
-   jupyter: Report generation
-   nbformat: Notebook formatting
