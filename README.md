# 📊 Stock Market Analysis Project

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Status](https://img.shields.io/badge/Status-Active-success.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## 🎯 Project Overview

A comprehensive stock market analysis tool built with Python that analyzes Indian stock market data, calculates technical indicators, and provides actionable insights for traders and investors.

## ✨ Features

- **Technical Indicators**
  - Simple Moving Averages (SMA 20, 50, 200)
  - Relative Strength Index (RSI)
  - Volatility Analysis
  - Price Returns Calculation

- **Visualizations**
  - Price trends with moving averages
  - RSI indicator charts
  - Trading volume analysis
  - Professional, publication-ready plots

- **Data Analysis**
  - Historical price analysis
  - Trend identification
  - Market sentiment indicators
  - Statistical insights

## 🛠️ Technologies Used

- **Python 3.8+**
- **Pandas** - Data manipulation and analysis
- **NumPy** - Numerical computations
- **Matplotlib** - Data visualization
- **Seaborn** - Statistical visualizations

## 📋 Prerequisites

```bash
python >= 3.8
pandas >= 1.3.0
numpy >= 1.21.0
matplotlib >= 3.4.0
seaborn >= 0.11.0
```

## 🚀 Installation

1. Clone the repository
```bash
git clone https://github.com/Kandarpa1995/Stock-Market-Analysis.git
cd Stock-Market-Analysis
```

2. Install required packages
```bash
pip install -r requirements.txt
```

3. Run the analysis
```bash
python stock_analysis.py
```

## 💡 Usage

### Basic Analysis

```python
from stock_analysis import StockAnalyzer
import pandas as pd

# Load your stock data
df = pd.read_csv('your_stock_data.csv')

# Initialize analyzer
analyzer = StockAnalyzer(df)

# Calculate indicators
analyzer.calculate_moving_averages()
analyzer.calculate_rsi()
analyzer.calculate_volatility()

# Generate visualizations
analyzer.plot_price_analysis()

# Get insights
insights = analyzer.generate_insights()
print(insights)
```

### Expected Data Format

Your CSV file should have the following columns:
- `Date` - Trading date (YYYY-MM-DD format)
- `Open` - Opening price
- `High` - Highest price
- `Low` - Lowest price
- `Close` - Closing price
- `Volume` - Trading volume

## 📊 Sample Output

The analysis generates:
- Stock price chart with moving averages
- RSI indicator visualization
- Trading volume bar chart
- Key statistical insights

## 🎓 What I Learned

- Implementing technical analysis indicators from scratch
- Data manipulation with Pandas for financial data
- Creating professional visualizations for financial analysis
- Object-oriented programming in Python
- Statistical analysis of time-series data

## 🔮 Future Enhancements

- [ ] Add MACD (Moving Average Convergence Divergence)
- [ ] Implement Bollinger Bands
- [ ] Add portfolio optimization features
- [ ] Create interactive dashboards with Plotly
- [ ] Add real-time data fetching from APIs
- [ ] Implement backtesting functionality

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to check the issues page.

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👤 Author

**Kandarpa**
- GitHub: [@Kandarpa1995](https://github.com/Kandarpa1995)
- Email: kandarpaduarah5@gmail.com

## 🙏 Acknowledgments

- Inspired by the Indian stock market trading community
- Part of my Data Analytics portfolio
- Built during my Google Data Analyst certification journey

---

⭐️ If you found this project helpful, please consider giving it a star!