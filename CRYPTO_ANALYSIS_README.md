# Cryptocurrency Correlation Heatmap Analysis

This project provides tools to analyze the correlation between major cryptocurrencies based on their price movements, which reflects collateral strength relationships.

## 📁 Files Included

1. **`crypto_correlation_heatmap.py`** - Full-featured script with real crypto data
2. **`crypto_correlation_demo.py`** - Demo version with simulated data (no dependencies)
3. **`13. Crypto Correlation Heatmap.ipynb`** - Interactive Jupyter notebook tutorial
4. **`requirements.txt`** - Python package dependencies

## 🚀 Quick Start

### Option 1: Demo Version (No Installation Required)

Run the demo with simulated data:

```bash
python crypto_correlation_demo.py
```

This shows how the correlation analysis works using simulated cryptocurrency data.

### Option 2: Real Cryptocurrency Data

1. **Install dependencies:**
```bash
pip install -r requirements.txt
```

2. **Run the analysis:**
```bash
python crypto_correlation_heatmap.py
```

This will:
- Fetch 3 months of real cryptocurrency price data
- Calculate correlations between 10 major cryptocurrencies
- Generate professional heatmap visualizations
- Save results as PNG files

### Option 3: Interactive Jupyter Notebook

1. **Install dependencies:**
```bash
pip install -r requirements.txt
jupyter notebook
```

2. **Open the notebook:**
   - Navigate to `13. Crypto Correlation Heatmap.ipynb`
   - Run cells step-by-step to learn interactively

## 📊 Cryptocurrencies Analyzed

- **BTC** (Bitcoin) - The original cryptocurrency
- **ETH** (Ethereum) - Smart contract platform
- **BNB** (Binance Coin) - Exchange token
- **XRP** (Ripple) - Payment protocol
- **ADA** (Cardano) - Smart contract platform
- **SOL** (Solana) - High-speed blockchain
- **DOGE** (Dogecoin) - Meme cryptocurrency
- **MATIC** (Polygon) - Layer 2 scaling solution
- **DOT** (Polkadot) - Multi-chain protocol
- **AVAX** (Avalanche) - Smart contract platform

## 🎨 Visualization Output

The scripts generate:

1. **Correlation Heatmap** - Color-coded visualization of correlations
2. **Price Performance Chart** - Normalized price trends
3. **Correlation Insights** - Statistical analysis of relationships

### Correlation Interpretation

- **> 0.7** (Strong Positive): Assets move together strongly - high collateral correlation
- **0.3 to 0.7** (Moderate): Some tendency to move together
- **-0.3 to 0.3** (Weak/None): Little relationship - EXCELLENT for diversification
- **< -0.3** (Negative): Move in opposite directions - natural hedge

## 💡 Use Cases

### Risk Management
- Understand how portfolio assets move together
- Identify concentration risk in correlated assets

### Portfolio Diversification
- Select cryptocurrencies with low correlations
- Reduce overall portfolio volatility

### Collateral Strategies
- Assess collateral strength relationships
- Manage leverage positions safely

### Trading Decisions
- Identify market structure patterns
- Spot arbitrage opportunities

## 🔧 Customization

### Change Time Period

Edit the `period` parameter:
```python
period = '1mo'   # 1 month
period = '3mo'   # 3 months (default)
period = '6mo'   # 6 months
period = '1y'    # 1 year
```

### Add More Cryptocurrencies

Edit the `CRYPTO_SYMBOLS` dictionary:
```python
CRYPTO_SYMBOLS = {
    'BTC': 'BTC-USD',
    'ETH': 'ETH-USD',
    'LINK': 'LINK-USD',  # Add Chainlink
    'UNI': 'UNI-USD',    # Add Uniswap
    # Add more...
}
```

### Change Color Scheme

Modify the `cmap` parameter:
```python
cmap='RdYlGn'    # Red-Yellow-Green (default)
cmap='coolwarm'  # Cool-Warm
cmap='viridis'   # Viridis
cmap='plasma'    # Plasma
```

## 📈 Output Files

After running the script, you'll find:

- `crypto_correlation_heatmap.png` - Returns-based correlation heatmap
- `crypto_price_correlation_heatmap.png` - Price-based correlation heatmap

## 🔍 Technical Details

### Correlation Methods

The analysis uses **Pearson correlation coefficient** to measure linear relationships between:

1. **Daily Returns** - Percentage change day-to-day (better for risk analysis)
2. **Absolute Prices** - Long-term trend relationships

### Data Source

- **Yahoo Finance** via `yfinance` library
- Real-time cryptocurrency market data
- Supports various time periods and intervals

## ⚠️ Important Notes

1. **Internet Connection Required** - The script fetches real-time data
2. **Market Hours** - Crypto markets operate 24/7, but data updates may have slight delays
3. **Historical Analysis** - Correlations change over time; past relationships don't guarantee future behavior
4. **Not Financial Advice** - This is an educational tool for analysis purposes only

## 🐛 Troubleshooting

### Import Errors
```bash
# Reinstall dependencies
pip install -r requirements.txt --upgrade
```

### No Data Fetched
- Check your internet connection
- Verify the cryptocurrency symbols are correct
- Try a different time period

### Visualization Not Showing
```python
# Add this line at the end
plt.show()
```

## 📚 Learning Resources

- [Correlation Analysis Basics](https://en.wikipedia.org/wiki/Pearson_correlation_coefficient)
- [Portfolio Diversification](https://www.investopedia.com/terms/d/diversification.asp)
- [Cryptocurrency Markets](https://www.coinbase.com/learn)

## 🤝 Contributing

Feel free to:
- Add more cryptocurrencies
- Implement additional correlation methods (Spearman, Kendall)
- Add more visualizations
- Improve documentation

## 📄 License

This is an educational project. Use at your own risk.

---

**Created for**: Begin Python - Learning Repository
**Last Updated**: November 2025
