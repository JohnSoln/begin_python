"""
Crypto Correlation Heatmap Analysis
====================================
This script analyzes the correlation between major cryptocurrencies
based on their price movements, which reflects collateral strength relationships.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta

try:
    import yfinance as yf
    print("yfinance imported successfully")
except ImportError:
    print("Installing yfinance...")
    import subprocess
    subprocess.check_call(['pip', 'install', 'yfinance'])
    import yfinance as yf

# Configuration
CRYPTO_SYMBOLS = {
    'BTC': 'BTC-USD',    # Bitcoin
    'ETH': 'ETH-USD',    # Ethereum
    'BNB': 'BNB-USD',    # Binance Coin
    'XRP': 'XRP-USD',    # Ripple
    'ADA': 'ADA-USD',    # Cardano
    'SOL': 'SOL-USD',    # Solana
    'DOGE': 'DOGE-USD',  # Dogecoin
    'MATIC': 'MATIC-USD',# Polygon
    'DOT': 'DOT-USD',    # Polkadot
    'AVAX': 'AVAX-USD',  # Avalanche
}

def fetch_crypto_data(symbols, period='3mo', interval='1d'):
    """
    Fetch cryptocurrency data from Yahoo Finance

    Parameters:
    -----------
    symbols : dict
        Dictionary of crypto symbols and their Yahoo Finance tickers
    period : str
        Time period for historical data (1mo, 3mo, 6mo, 1y, 2y, 5y, max)
    interval : str
        Data interval (1d, 1wk, 1mo)

    Returns:
    --------
    pd.DataFrame : DataFrame with closing prices for all cryptocurrencies
    """
    print(f"Fetching crypto data for period: {period}")

    data = pd.DataFrame()

    for name, ticker in symbols.items():
        try:
            print(f"Downloading {name} ({ticker})...")
            crypto_data = yf.download(ticker, period=period, interval=interval, progress=False)
            if not crypto_data.empty:
                data[name] = crypto_data['Close']
            else:
                print(f"Warning: No data available for {name}")
        except Exception as e:
            print(f"Error downloading {name}: {str(e)}")

    # Drop any rows with missing data
    data = data.dropna()

    print(f"\nData shape: {data.shape}")
    print(f"Date range: {data.index[0]} to {data.index[-1]}")

    return data

def calculate_returns(prices):
    """
    Calculate daily returns from price data

    Parameters:
    -----------
    prices : pd.DataFrame
        DataFrame with closing prices

    Returns:
    --------
    pd.DataFrame : DataFrame with daily returns
    """
    returns = prices.pct_change().dropna()
    return returns

def calculate_correlation_matrix(data, method='pearson'):
    """
    Calculate correlation matrix

    Parameters:
    -----------
    data : pd.DataFrame
        DataFrame with price or return data
    method : str
        Correlation method ('pearson', 'spearman', 'kendall')

    Returns:
    --------
    pd.DataFrame : Correlation matrix
    """
    correlation_matrix = data.corr(method=method)
    return correlation_matrix

def plot_correlation_heatmap(correlation_matrix, title='Cryptocurrency Correlation Heatmap',
                             figsize=(12, 10), cmap='coolwarm', annot=True, fmt='.2f'):
    """
    Create a heatmap visualization of the correlation matrix

    Parameters:
    -----------
    correlation_matrix : pd.DataFrame
        Correlation matrix to visualize
    title : str
        Plot title
    figsize : tuple
        Figure size (width, height)
    cmap : str
        Color map for the heatmap
    annot : bool
        Whether to annotate cells with values
    fmt : str
        String formatting for annotations
    """
    plt.figure(figsize=figsize)

    # Create heatmap
    sns.heatmap(correlation_matrix,
                annot=annot,
                fmt=fmt,
                cmap=cmap,
                center=0,
                square=True,
                linewidths=1,
                cbar_kws={"shrink": 0.8},
                vmin=-1,
                vmax=1)

    plt.title(title, fontsize=16, fontweight='bold', pad=20)
    plt.xlabel('Cryptocurrency', fontsize=12, fontweight='bold')
    plt.ylabel('Cryptocurrency', fontsize=12, fontweight='bold')
    plt.xticks(rotation=45, ha='right')
    plt.yticks(rotation=0)
    plt.tight_layout()

    return plt.gcf()

def analyze_correlation_strength(correlation_matrix):
    """
    Analyze and print correlation strength insights

    Parameters:
    -----------
    correlation_matrix : pd.DataFrame
        Correlation matrix
    """
    print("\n" + "="*60)
    print("CORRELATION ANALYSIS")
    print("="*60)

    # Get upper triangle of correlation matrix (to avoid duplicates)
    mask = np.triu(np.ones_like(correlation_matrix, dtype=bool), k=1)
    upper_tri = correlation_matrix.where(mask)

    # Find strongest positive correlations
    print("\n📈 STRONGEST POSITIVE CORRELATIONS (Highest Collateral Strength):")
    print("-" * 60)
    correlations = []
    for i in range(len(upper_tri.columns)):
        for j in range(i):
            if not np.isnan(upper_tri.iloc[j, i]):
                correlations.append({
                    'Pair': f"{upper_tri.columns[i]} - {upper_tri.index[j]}",
                    'Correlation': upper_tri.iloc[j, i]
                })

    correlations_df = pd.DataFrame(correlations).sort_values('Correlation', ascending=False)
    print(correlations_df.head(10).to_string(index=False))

    # Find weakest correlations (most diversified)
    print("\n📉 WEAKEST CORRELATIONS (Most Diversified):")
    print("-" * 60)
    print(correlations_df.tail(10).to_string(index=False))

    # Average correlation for each cryptocurrency
    print("\n📊 AVERAGE CORRELATION BY CRYPTOCURRENCY:")
    print("-" * 60)
    avg_corr = correlation_matrix.mean().sort_values(ascending=False)
    for crypto, corr in avg_corr.items():
        print(f"{crypto:8s}: {corr:.4f}")

    print("\n" + "="*60)
    print("INTERPRETATION:")
    print("="*60)
    print("• Correlation > 0.7  : Strong positive relationship (move together)")
    print("• Correlation 0.3-0.7: Moderate positive relationship")
    print("• Correlation -0.3-0.3: Weak/no relationship (good for diversification)")
    print("• Correlation < -0.3 : Negative relationship (move opposite)")
    print("="*60 + "\n")

def main():
    """
    Main function to run the crypto correlation analysis
    """
    print("="*60)
    print("CRYPTOCURRENCY CORRELATION ANALYSIS")
    print("="*60 + "\n")

    # Step 1: Fetch cryptocurrency data
    crypto_prices = fetch_crypto_data(CRYPTO_SYMBOLS, period='3mo', interval='1d')

    if crypto_prices.empty:
        print("Error: No data was fetched. Please check your internet connection.")
        return

    # Step 2: Calculate daily returns
    print("\nCalculating daily returns...")
    crypto_returns = calculate_returns(crypto_prices)

    # Step 3: Calculate correlation matrix (based on returns)
    print("Calculating correlation matrix...")
    correlation_matrix = calculate_correlation_matrix(crypto_returns, method='pearson')

    # Step 4: Analyze correlation strength
    analyze_correlation_strength(correlation_matrix)

    # Step 5: Create and display heatmap
    print("Creating correlation heatmap...")
    fig = plot_correlation_heatmap(
        correlation_matrix,
        title='Cryptocurrency Correlation Heatmap (3-Month Returns)',
        figsize=(12, 10),
        cmap='RdYlGn',  # Red-Yellow-Green colormap
        annot=True,
        fmt='.2f'
    )

    # Save the figure
    output_file = 'crypto_correlation_heatmap.png'
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    print(f"\n✅ Heatmap saved as: {output_file}")

    # Show the plot
    plt.show()

    # Optional: Also create a price-based correlation (alternative view)
    print("\n" + "="*60)
    print("ALTERNATIVE VIEW: Price-based Correlation")
    print("="*60)
    price_correlation = calculate_correlation_matrix(crypto_prices, method='pearson')

    fig2 = plot_correlation_heatmap(
        price_correlation,
        title='Cryptocurrency Price Correlation (3-Month)',
        figsize=(12, 10),
        cmap='RdYlGn',
        annot=True,
        fmt='.2f'
    )

    output_file2 = 'crypto_price_correlation_heatmap.png'
    plt.savefig(output_file2, dpi=300, bbox_inches='tight')
    print(f"✅ Price correlation heatmap saved as: {output_file2}")
    plt.show()

    print("\n" + "="*60)
    print("ANALYSIS COMPLETE!")
    print("="*60)

if __name__ == "__main__":
    main()
