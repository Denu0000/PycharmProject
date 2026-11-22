def fit_line_2_points(p1, p2):
    x1, y1 = p1
    x2, y2 = p2

    if x1 == x2:
        raise ValueError("Pisteillä ei voi olla sama x-koordinaatti.")

    a = (y2 - y1) / (x2 - x1)
    b = y1 - a * x1
    return a, b


import numpy as np


# 1. SSE-lauseke
def compute_sse(y_true, y_pred):
    return np.sum((y_true - y_pred) ** 2)


# 2. Suoran sovitus kahdelle pisteelle
def fit_line_2_points(p1, p2):
    x1, y1 = p1
    x2, y2 = p2
    a = (y2 - y1) / (x2 - x1)
    b = y1 - a * x1
    return a, b


# 3. Sovitus N:lle pisteelle edellistä funktiota käyttäen (max 100 epochia)
def fit_line_n_points(X, Y, max_epochs=100):
    n = len(X)
    best_a = None
    best_b = None
    min_sse = float("inf")

    # Käydään läpi pistepareja enintään 100 kierrosta
    epochs = 0
    for i in range(n):
        for j in range(i + 1, n):
            if epochs >= max_epochs:
                break

            # Ohitetaan pisteet, joilla on sama x-koordinaatti
            if X[i] == X[j]:
                continue

            # Sovitetaan suora kahden pisteen avulla (Kohta 2)
            a, b = fit_line_2_points((X[i], Y[i]), (X[j], Y[j]))

            # Ennuste kaikille pisteille: y_hat = ax + b
            y_pred = a * X + b

            # Lasketaan SSE (Kohta 1)
            current_sse = compute_sse(Y, y_pred)

            # Päivitetään paras suora
            if current_sse < min_sse:
                min_sse = current_sse
                best_a = a
                best_b = b

            epochs += 1

        if epochs >= max_epochs:
            break

    return best_a, best_b, min_sse


# --- Testaus ---
# Esimerkkidata N pisteelle
x_data = np.array([1.0, 2.0, 3.0, 4.0, 5.0, 6.0])
y_data = np.array([2.1, 2.9, 3.7, 4.2, 5.1, 5.8])

best_a, best_b, best_sse = fit_line_n_points(x_data, y_data, max_epochs=100)

print(f"Paras a: {best_a:.4f}")
print(f"Paras b: {best_b:.4f}")
print(f"Pienin SSE: {best_sse:.4f}")