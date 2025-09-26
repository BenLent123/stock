from stocktracker import tracker

def main():

    stock_requested = tracker(input("enter stock: "))    

    print(stock_requested)

    return None

if __name__ == "__main__":
    main()
