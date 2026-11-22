import yfinance as yf
import numpy as np
import pandas as pd
import torch
import torch.nn as nn
import torch.optim as optim
from sklearn.preprocessing import MinMaxScaler

tickers = [
        'NDA-FI.HE', 'NOKIA.HE', 'KNEBV.HE', 'SAMPO.HE', 'NESTE.HE',
        'FORTUM.HE', 'WRT1V.HE', 'METSO.HE', 'UPM.HE', 'ORNBV.HE',
        'KESKOB.HE', 'STERV.HE', 'KCR.HE', 'ELISA.HE', 'VALMT.HE',
        'HIAB.HE', 'HUH1V.HE', 'MANTA.HE', 'OUT1V.HE', 'KEMIRA.HE',
        'TYRES.HE', 'TIETO.HE', 'LUMO.HE', 'BITTI.HE', 'QTCOM.HE'
        ]

M_HISTORY = 100
K_FUTURE = 10
EPOCHS = 100
LEARNING_RATE = 0.001


# 2. Neural Network Structure
class StockPredictorNN(nn.Module):
    def __init__(self, input_size=100, hidden_size=64, output_size=10):
        super(StockPredictorNN, self).__init__()
        # First linear layer with a non-linearity (ReLU)
        self.fc1 = nn.Linear(input_size, hidden_size)
        self.relu = nn.ReLU()
        # Second linear layer (output)
        self.fc2 = nn.Linear(hidden_size, output_size)

    def forward(self, x):
        out = self.fc1(x)
        out = self.relu(out)
        out = self.fc2(out)
        return out


# 3. Sliding Window Function
def create_sliding_window(data, M, K):
    """
    Converts 1D array of prices into sliding window matrices X and Y.
    Next row is the previous row shifted by 1 position.
    """
    X, Y = [], []
    for i in range(len(data) - M - K + 1):
        X.append(data[i: i + M])
        Y.append(data[i + M: i + M + K])
    return np.array(X), np.array(Y)


# 4. Main Execution and Training Loop
def main():
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    company_mse_results = {}
    kemira_prediction = None

    for ticker in tickers:
        print(f"\nProcessing {ticker}...")

        # Download data: Training (up to 2025) and Testing (2026)
        data = yf.download(ticker, start='2020-01-01', end='2026-09-26', auto_adjust=False)
        if data.empty:
            print(f"No data found for {ticker}. Skipping.")
            continue

        prices = data['Adj Close'].values.reshape(-1, 1)
        dates = data.index

        # Split data chronologically
        train_mask = dates.year <= 2025
        test_mask = dates.year == 2026

        train_data_raw = prices[train_mask]
        test_data_raw = prices[test_mask]

        if len(train_data_raw) < M_HISTORY + K_FUTURE or len(test_data_raw) < M_HISTORY + K_FUTURE:
            print(f"Not enough data for sliding window for {ticker}. Skipping.")
            continue

        # Scale data (highly recommended for neural network stability)
        scaler = MinMaxScaler()
        train_scaled = scaler.fit_transform(train_data_raw).flatten()
        test_scaled = scaler.transform(test_data_raw).flatten()

        # Create X_S_100 and Y_S_10 matrices
        x_train, y_train = create_sliding_window(train_scaled, M_HISTORY, K_FUTURE)
        x_test, y_test = create_sliding_window(test_scaled, M_HISTORY, K_FUTURE)

        # Convert to PyTorch tensors
        x_train_t = torch.FloatTensor(x_train).to(device)
        y_train_t = torch.FloatTensor(y_train).to(device)
        x_test_t = torch.FloatTensor(x_test).to(device)
        y_test_t = torch.FloatTensor(y_test).to(device)

        # Initialize Network, Loss function, and Optimizer
        model = StockPredictorNN(input_size=M_HISTORY, hidden_size=64, output_size=K_FUTURE).to(device)
        criterion = nn.MSELoss()
        optimizer = optim.Adam(model.parameters(), lr=LEARNING_RATE)

        # Train the model
        model.train()
        for epoch in range(EPOCHS):
            optimizer.zero_grad()
            outputs = model(x_train_t)
            loss = criterion(outputs, y_train_t)
            loss.backward()
            optimizer.step()

        # Evaluate on Test Data (2026)
        model.eval()
        with torch.no_grad():
            test_predictions = model(x_test_t)
            test_mse = criterion(test_predictions, y_test_t).item()
            company_mse_results[ticker] = test_mse
            print(f"{ticker} Test MSE: {test_mse:.6f}")

        # Special Requirement: Estimate KEMIRA price for Monday, Sept 28, 2026
        if ticker == 'KEMIRA.HE':
            # Get the very last 100 days of available data (up to Sept 25, 2026)
            latest_100_days = prices[-M_HISTORY:]
            latest_100_scaled = scaler.transform(latest_100_days).flatten()

            input_tensor = torch.FloatTensor(latest_100_scaled).unsqueeze(0).to(device)

            with torch.no_grad():
                future_10_days_scaled = model(input_tensor).cpu().numpy().flatten()

            # Inverse transform to get actual prices
            future_10_days_prices = scaler.inverse_transform(future_10_days_scaled.reshape(-1, 1)).flatten()

            # The first prediction in the K=10 output represents the next immediate trading day (Sept 28)
            kemira_prediction = future_10_days_prices[0]

    # Final Output Reporting
    print("\n" + "=" * 40)
    print("FINAL TEST MSE REPORT (2026 DATA)")
    print("=" * 40)
    for ticker, mse in sorted(company_mse_results.items(), key=lambda item: item[1]):
        print(f"{ticker}: {mse:.6f}")

    print("\n" + "=" * 40)
    if kemira_prediction is not None:
        print(f"Estimated Adjusted Close Price for KEMIRA on Monday, Sept 28, 2026: {kemira_prediction:.2f} EUR")
    else:
        print("Could not generate KEMIRA prediction (check data availability).")
    print("=" * 40)


if __name__ == "__main__":
    main()