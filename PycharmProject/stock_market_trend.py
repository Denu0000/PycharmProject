import yfinance as yf
import matplotlib.pyplot as plt
import numpy as np


def my_linfit(x, y):
    n = len(x)
    sum_x = np.sum(x)
    sum_y = np.sum(y)
    sum_xy = np.sum(x * y)
    sum_xx = np.sum(x * x)
    a = (n * sum_xy - sum_x * sum_y) / (n * sum_xx - sum_x * sum_x)
    b = (sum_y - a * sum_x) / n
    return a, b


if __name__ == '__main__':
    tickers = [
        'NDA-FI.HE', 'NOKIA.HE', 'KNEBV.HE', 'SAMPO.HE', 'NESTE.HE',
        'FORTUM.HE', 'WRT1V.HE', 'METSO.HE', 'UPM.HE', 'ORNBV.HE',
        'KESKOB.HE', 'STERV.HE', 'KCR.HE', 'ELISA.HE', 'VALMT.HE',
        'HIAB.HE', 'HUH1V.HE', 'MANTA.HE', 'OUT1V.HE', 'KEMIRA.HE',
        'TYRES.HE', 'TIETO.HE', 'LUMO.HE', 'BITTI.HE', 'QTCOM.HE'
    ]

    data = yf.download(tickers, start='2022-02-24', end='2026-09-30')

    try:
        data = data['Adj Close']
    except KeyError:
        data = data['Close']

    underrated_scores = []

    for ticker in data.columns:
        series = data[ticker].dropna()
        y = series.values
        if len(y) < 2:
            continue

        x = np.arange(len(y))

        a, b = my_linfit(x, y)
        trend = a * x + b

        perf_orig = (y[-1] / y[0] - 1) * 100
        perf_trend = (y[-1] / trend[-1] - 1) * 100

        underrated_scores.append((ticker, perf_trend))

        plt.figure(figsize=(10, 5))
        plt.plot(series.index, y)
        plt.plot(series.index, trend)
        plt.title(f"{ticker} | vs Orig: {perf_orig:.1f}% | vs Trend: {perf_trend:.1f}%")
        plt.show()

    underrated_scores.sort(key=lambda item: item[1])

    print("\nThe three most underrated firms:")
    for i, (ticker, score) in enumerate(underrated_scores[:3], 1):
        print(f"{i}. {ticker}: {score:.2f} %")