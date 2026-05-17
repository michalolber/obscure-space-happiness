import yfinance as yf
import matplotlib.pyplot as plt

def get_stock_data(ticker):
    stock = yf.Ticker(ticker)
    data = stock.history(period="1y")
    return data
dane = get_stock_data("PKO.WA")


plt.plot(dane.index, dane['Close'])
plt.title("PKO Stock Price")
plt.xlabel("Date")
plt.ylabel("Price")
plt.savefig("pko_stock_price.png")

