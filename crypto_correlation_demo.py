"""
Crypto Correlation Heatmap - Simple Demo Version
=================================================
This demo version uses simulated data to show how the correlation analysis works.
For real cryptocurrency data, use crypto_correlation_heatmap.py with dependencies installed.
"""

import random
import math

# Simple demo without external dependencies
print("="*60)
print("CRYPTOCURRENCY CORRELATION HEATMAP - DEMO")
print("="*60)
print("\nThis is a demonstration version using simulated data.")
print("For real crypto data, install dependencies:")
print("  pip install -r requirements.txt")
print("Then run: python crypto_correlation_heatmap.py")
print("\n" + "="*60 + "\n")

# Simulate some crypto price data
cryptos = ['BTC', 'ETH', 'BNB', 'XRP', 'ADA', 'SOL']
days = 90

# Generate correlated returns (simulated)
random.seed(42)

# Create base market movement
market_movement = [random.gauss(0, 0.02) for _ in range(days)]

# Create crypto-specific movements with varying correlations
crypto_returns = {}
for crypto in cryptos:
    # Mix of market movement and crypto-specific movement
    market_weight = random.uniform(0.5, 0.9)  # How much it follows market
    returns = []
    for i in range(days):
        market_component = market_movement[i] * market_weight
        specific_component = random.gauss(0, 0.015) * (1 - market_weight)
        returns.append(market_component + specific_component)
    crypto_returns[crypto] = returns

# Calculate correlation matrix manually
def calculate_correlation(x, y):
    """Calculate Pearson correlation coefficient"""
    n = len(x)
    mean_x = sum(x) / n
    mean_y = sum(y) / n

    numerator = sum((x[i] - mean_x) * (y[i] - mean_y) for i in range(n))
    denominator_x = math.sqrt(sum((x[i] - mean_x)**2 for i in range(n)))
    denominator_y = math.sqrt(sum((y[i] - mean_y)**2 for i in range(n)))

    if denominator_x == 0 or denominator_y == 0:
        return 0

    return numerator / (denominator_x * denominator_y)

# Build correlation matrix
print("CORRELATION MATRIX:")
print("="*60)
print(f"{'':6s}", end='')
for crypto in cryptos:
    print(f"{crypto:>8s}", end='')
print()

correlation_matrix = {}
for crypto1 in cryptos:
    correlation_matrix[crypto1] = {}
    print(f"{crypto1:6s}", end='')
    for crypto2 in cryptos:
        if crypto1 == crypto2:
            corr = 1.0
        else:
            corr = calculate_correlation(crypto_returns[crypto1], crypto_returns[crypto2])
        correlation_matrix[crypto1][crypto2] = corr
        print(f"{corr:8.3f}", end='')
    print()

# Find strongest correlations
print("\n" + "="*60)
print("CORRELATION INSIGHTS:")
print("="*60)

correlations = []
for i, crypto1 in enumerate(cryptos):
    for j, crypto2 in enumerate(cryptos):
        if i < j:  # Only upper triangle
            corr = correlation_matrix[crypto1][crypto2]
            correlations.append((crypto1, crypto2, corr))

correlations.sort(key=lambda x: x[2], reverse=True)

print("\n📈 Strongest Positive Correlations:")
print("-" * 60)
for crypto1, crypto2, corr in correlations[:5]:
    bar = '█' * int(corr * 40)
    print(f"{crypto1}-{crypto2:4s}: {bar} {corr:.3f}")

print("\n📉 Weakest Correlations (Best for Diversification):")
print("-" * 60)
for crypto1, crypto2, corr in correlations[-5:]:
    bar = '░' * int((1 - abs(corr)) * 40)
    print(f"{crypto1}-{crypto2:4s}: {bar} {corr:.3f}")

# Calculate average correlation for each crypto
print("\n📊 Average Correlation by Cryptocurrency:")
print("-" * 60)
avg_corrs = []
for crypto in cryptos:
    corrs = [correlation_matrix[crypto][other] for other in cryptos if other != crypto]
    avg = sum(corrs) / len(corrs)
    avg_corrs.append((crypto, avg))

avg_corrs.sort(key=lambda x: x[1], reverse=True)
for crypto, avg in avg_corrs:
    bar = '█' * int(avg * 40)
    print(f"{crypto:6s} │ {bar} {avg:.3f}")

# ASCII heatmap
print("\n" + "="*60)
print("ASCII CORRELATION HEATMAP:")
print("="*60)
print("Legend: ██ = high (>0.7)  ▓▓ = medium (0.4-0.7)  ░░ = low (<0.4)")
print()

print(f"{'':6s}", end='')
for crypto in cryptos:
    print(f"{crypto:>6s}", end='')
print()

for crypto1 in cryptos:
    print(f"{crypto1:6s}", end='')
    for crypto2 in cryptos:
        corr = correlation_matrix[crypto1][crypto2]
        if corr > 0.7:
            symbol = '██'
        elif corr > 0.4:
            symbol = '▓▓'
        else:
            symbol = '░░'
        print(f"{symbol:>6s}", end='')
    print()

print("\n" + "="*60)
print("INTERPRETATION GUIDE:")
print("="*60)
print("🟢 High Correlation (>0.7):")
print("   → Assets move together strongly")
print("   → High collateral strength correlation")
print("   → Poor for diversification")
print("\n🟡 Medium Correlation (0.4-0.7):")
print("   → Some tendency to move together")
print("   → Moderate collateral relationship")
print("\n⚪ Low Correlation (<0.4):")
print("   → Little relationship")
print("   → GOOD for portfolio diversification")
print("   → Independent price movements")
print("\n" + "="*60)
print("\n💡 For a visual heatmap with real crypto data:")
print("   1. Install dependencies: pip install -r requirements.txt")
print("   2. Run: python crypto_correlation_heatmap.py")
print("   3. Or use the Jupyter notebook: 13. Crypto Correlation Heatmap.ipynb")
print("="*60)
