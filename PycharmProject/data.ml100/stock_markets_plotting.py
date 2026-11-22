import yfinance as yf
import matplotlib.pyplot as plt

omxh25_tickers = [
    "NDA-FI.HE", "NOKIA.HE", "KNEBV.HE", "SAMPO.HE", "NESTE.HE",
    "FORTUM.HE", "WRT1V.HE", "METSO.HE", "UPM.HE", "ORNBV.HE",
    "KESKOB.HE", "STERV.HE", "KCR.HE", "ELISA.HE", "VALMT.HE",
    "HIAB.HE", "HUH1V.HE", "MANTA.HE", "OUT1V.HE", "KEMIRA.HE",
    "TYRES.HE", "LUMO.HE", "TIETO.HE", "BITTI.HE", "QTCOM.HE"
]

start_date = '2020-01-01'
end_date = '2026-06-25'

highest_profit = 0
profitable_company = ""

for ticker in omxh25_tickers:
    data = yf.download(ticker, start_date, end_date, auto_adjust=False)
    start_price = data['Adj Close'].iloc[0].item()
    end_price = data['Adj Close'].iloc[-1].item()

    profit = end_price / start_price * 100 - 100

    if profit > highest_profit:
        highest_profit = profit
        profitable_company = ticker

    data['Adj Close'].plot()
    plt.show()

print(f'The most profitable company: {profitable_company} with a profit of {highest_profit:.2f}%')