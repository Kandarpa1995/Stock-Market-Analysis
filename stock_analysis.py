"""
Stock Market Analysis - Indian Nifty 50 Stocks
Author: Kandarpa
Description: Analysis of Indian stock market data with technical indicators and visualizations
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

# Set style for better visualizations
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

class StockAnalyzer:
    """Class to analyze stock market data"""
    
    def __init__(self, data):
        self.data = data
        self.data['Date'] = pd.to_datetime(self.data['Date'])
        self.data = self.data.sort_values('Date')
        
    def calculate_moving_averages(self, windows=[20, 50, 200]):
        """Calculate Simple Moving Averages"""
        for window in windows:
            self.data[f'SMA_{window}'] = self.data['Close'].rolling(window=window).mean()
        return self.data
    
    def calculate_rsi(self, period=14):
        """Calculate Relative Strength Index"""
        delta = self.data['Close'].diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
        rs = gain / loss
        self.data['RSI'] = 100 - (100 / (1 + rs))
        return self.data
    
    def calculate_volatility(self, window=30):
        """Calculate rolling volatility"""
        self.data['Returns'] = self.data['Close'].pct_change()
        self.data['Volatility'] = self.data['Returns'].rolling(window=window).std() * np.sqrt(252)
        return self.data
    
    def plot_price_analysis(self):
        """Create comprehensive price analysis plot"""
        fig, axes = plt.subplots(3, 1, figsize=(14, 10))
        
        # Price and Moving Averages
        axes[0].plot(self.data['Date'], self.data['Close'], label='Close Price', linewidth=2)
        axes[0].plot(self.data['Date'], self.data['SMA_20'], label='20-Day SMA', linestyle='--')
        axes[0].plot(self.data['Date'], self.data['SMA_50'], label='50-Day SMA', linestyle='--')
        axes[0].set_title('Stock Price with Moving Averages', fontsize=14, fontweight='bold')
        axes[0].set_ylabel('Price (₹)')
        axes[0].legend()
        axes[0].grid(True, alpha=0.3)
        
        # RSI
        axes[1].plot(self.data['Date'], self.data['RSI'], color='purple', linewidth=2)
        axes[1].axhline(y=70, color='r', linestyle='--', label='Overbought (70)')
        axes[1].axhline(y=30, color='g', linestyle='--', label='Oversold (30)')
        axes[1].set_title('Relative Strength Index (RSI)', fontsize=14, fontweight='bold')
        axes[1].set_ylabel('RSI')
        axes[1].legend()
        axes[1].grid(True, alpha=0.3)
        
        # Volume
        axes[2].bar(self.data['Date'], self.data['Volume'], color='steelblue', alpha=0.7)
        axes[2].set_title('Trading Volume', fontsize=14, fontweight='bold')
        axes[2].set_ylabel('Volume')
        axes[2].set_xlabel('Date')
        axes[2].grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig('stock_analysis.png', dpi=300, bbox_inches='tight')
        print("Analysis plot saved as 'stock_analysis.png'")
        
    def generate_insights(self):
        """Generate key insights from the analysis"""
        latest_price = self.data['Close'].iloc[-1]
        price_change = ((latest_price - self.data['Close'].iloc[0]) / self.data['Close'].iloc[0]) * 100
        avg_volume = self.data['Volume'].mean()
        latest_rsi = self.data['RSI'].iloc[-1]
        volatility = self.data['Volatility'].iloc[-1]
        
        insights = {
            'Latest Price': f'₹{latest_price:.2f}',
            'Price Change (%)': f'{price_change:.2f}%',
            'Average Volume': f'{avg_volume:,.0f}',
            'Current RSI': f'{latest_rsi:.2f}',
            'Volatility': f'{volatility*100:.2f}%'
        }
        
        return insights

# Example usage
if __name__ == "__main__":
    # Load your stock data (CSV format with Date, Open, High, Low, Close, Volume columns)
    # df = pd.read_csv('stock_data.csv')
    
    # For demonstration, create sample data
    dates = pd.date_range(start='2024-01-01', end='2026-01-01', freq='D')
    np.random.seed(42)
    
    sample_data = pd.DataFrame({
        'Date': dates,
        'Open': np.random.uniform(1000, 1500, len(dates)),
        'High': np.random.uniform(1100, 1600, len(dates)),
        'Low': np.random.uniform(900, 1400, len(dates)),
        'Close': np.random.uniform(1000, 1500, len(dates)),
        'Volume': np.random.randint(1000000, 5000000, len(dates))
    })
    
    # Initialize analyzer
    analyzer = StockAnalyzer(sample_data)
    
    # Perform analysis
    analyzer.calculate_moving_averages()
    analyzer.calculate_rsi()
    analyzer.calculate_volatility()
    
    # Generate visualizations
    analyzer.plot_price_analysis()
    
    # Get insights
    insights = analyzer.generate_insights()
    print("\n=== Stock Analysis Insights ===")
    for key, value in insights.items():
        print(f"{key}: {value}")