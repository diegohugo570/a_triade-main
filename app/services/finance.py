import json

import pandas as pd
import yfinance as yf


class Finance:

    def __init__(self, ticker: str, period: str = "1y", interval: str = "1d"):
        self.ticker = ticker
        self.period = period
        self.interval = interval
        self.ticker_object = yf.Ticker(ticker)

    def _get_history(self) -> pd.DataFrame:
        return self.ticker_object.history(period = self.period, interval = self.interval)

    def calc_statistics(self) -> dict:
        df = self._get_history()
        if df.empty:
            return {
                "error": f"ticker {self.ticker} not found"
            }
        df['Return'] = df['Close'].pct_change()
        df['Diff'] = df['Close'].diff()

        # Statistcs
        avg_return = df['Return'].mean()
        median_return = df['Return'].median()
        volatility = df['Return'].std()
        max_return = df['Return'].max()
        max_price = df['Close'].max()
        min_return = df['Return'].min()
        min_price = df['Close'].min()
        cumulative_return = df['Close'].iloc[-1]/df['Close'].iloc[0] - 1
        current_price = df['Close'].iloc[-1]
        
        # RSI calc
        delta = df['Diff']
        gains = (delta.where(delta > 0, 0)).rolling(window = 14).mean()
        losses = (-delta.where(delta < 0, 0)).rolling(window = 14).mean()
        rs = (gains/losses)
        rsi = 100 - (100/(1 + rs.iloc[-1]))
        
        # Return statistics
        return {
            "ticker": self.ticker,
            "period": self.period,
            "avg_daily_return": float(avg_return),
            "median_daily_return": float(median_return),
            "volatility_std_return": float(volatility),
            "max_daily_return": float(max_return),
            "min_daily_return": float(min_return),
            "max_closing_price": float(max_price),
            "min_closing_price": float(min_price),
            "current_closing_price": float(current_price),
            "cumulative_return": float(cumulative_return),
            "rsi": float(rsi)
        }

    def get_text_summary(self) -> str:
        return json.dumps(self.calc_statistics(), indent=4)

