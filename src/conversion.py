from yahooquery import search


# only takes a string input // finds symbol for a stock name
"""
Converts the stock name like apple to its symbol if available
"""

def conv_name2symbol(stock_name: str):
    try:
        if not stock_name:
            print("err - no stock name provided")
            return None

        if not isinstance(stock_name, str):  # check if name is a string
            print("err - stock name is not a string")
            return None

        result = search(stock_name)

        if not result:
            print("err - no search result for stock")
            return None

        # Check if 'quotes' key exists
        if "quotes" not in result:
            print("err - no quotes key found in result")
            return None

        # Check if quotes list is not empty
        if not result["quotes"]:
            print("err - quotes list empty")
            return None

        # Check if first quote has 'symbol'
        if "symbol" not in result["quotes"][0]:
            print("err - qoute has no symbol")
            return None

        stock_symbol = result["quotes"][0]["symbol"]
        return stock_symbol

    # handles other errors
    except KeyError as e:
        print(f"Key error: {e} - Invalid response structure")
        return None
    except IndexError as e:
        print(f"Index error: {e} - No search results found")
        return None
    except Exception as e:
        print(f"Unexpected error: {e}")
        return None
