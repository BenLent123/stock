from conversion import conv_name2symbol
from stockinfo import get_stock_data

def tracker(stock_name: str):
    stock_symbol = conv_name2symbol(stock_name)

    if not stock_symbol:
        print("err - no symbol found")
        return None
        
    stock_data = get_stock_data(stock_symbol)

    if not stock_data:
        print("err - no data found")
        return None
    
    return stock_data

    
    