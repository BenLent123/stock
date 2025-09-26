import yfinance as yf
import pandas as pd


"""
Call conversion code first to convert stock name to symbol
EXAMPLE USAGE
# Get 1 month data for graphing
#month_data = stock_data["historical_data"]["1_month"]
#prices = month_data['Close']
#dates = month_data.index

# Get quick stats
#month_stats = stock_data["price_summary"]["1_month"] 
#print(f"Month change: {month_stats['change_pct']:.1f}%")

"""


# gets a dictionary of stock info from yfinance via stock symbol
def get_stock_data(stock_symbol: str):

    if not stock_symbol:
        print("err - no stock symbol provided")
        return None

    if not isinstance(stock_symbol, str):
        print("stock symbol is not a string")
        return None

    try:
        ticker = yf.Ticker(stock_symbol)

        try:
            year_data = ticker.history(period="1y")

            if year_data.empty:
                print(f"Err - no data found for {stock_symbol}")
                return None

        except Exception as e:
            print(f"err - fetching data: {e}")
            return None

        try:
            # Better structure - organize by timeframe for easy graphing
            historical_data = {
                "1_week": year_data.tail(7),
                "1_month": year_data.tail(30),
                "3_months": year_data.tail(90),
                "6_months": year_data.tail(180),
                "1_year": year_data,
            }

            # Create summary statistics for each timeframe
            price_summary = {}
            for period, data in historical_data.items():
                if not data.empty:
                    price_summary[period] = {
                        "current": data["Close"].iloc[-1],
                        "high": data["High"].max(),
                        "low": data["Low"].min(),
                        "avg": data["Close"].mean(),
                        "change": data["Close"].iloc[-1] - data["Close"].iloc[0],
                        "change_pct": (
                            (data["Close"].iloc[-1] / data["Close"].iloc[0]) - 1
                        )
                        * 100,
                        "dates": [data.index[0], data.index[-1]],
                        "data_points": len(data),
                    }

        except Exception as e:
            print(f"err - processing data: {e}")
            return None

        try:
            stock_info = ticker.info

            if not stock_info:
                print(f"err - No company info found for {stock_symbol}")
                return None

            if "symbol" not in stock_info:
                print("err - This might be an invalid stock symbol")
                return None

            basic_info = {
                "symbol": stock_info.get("symbol", stock_symbol),
                "company_name": stock_info.get(
                    "longName", stock_info.get("shortName", "Unknown")
                ),
                "current_price": stock_info.get(
                    "currentPrice", stock_info.get("regularMarketPrice")
                ),
                "previous_close": stock_info.get("previousClose"),
                "market_cap": stock_info.get("marketCap"),
                "sector": stock_info.get("sector"),
                "currency": stock_info.get("currency", "USD"),
            }

        except Exception as e:
            print(f"err - fetching company info: {e}")
            return None

        return {
            "ticker": ticker,
            "historical_data": historical_data,  # Better structure for graphing
            "price_summary": price_summary,  # Quick stats
            "info": basic_info,
        }

    except Exception as e:
        print(f"err - unexpected error: {e}")
        return None
