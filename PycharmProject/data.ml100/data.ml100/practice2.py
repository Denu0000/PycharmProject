import numpy as np

# 1. Sigmoid-aktivaatio
def sigmoid(z):
    return 1 / (1 + np.exp(-z))

# 2. Neuroni kolmelle syötteelle ja kiinteälle biasille b = 1.0
def neuron(X, weights, bias=1.0):
    # z = w1*x1 + w2*x2 + w3*x3 + b
    z = np.dot(X, weights) + bias
    return sigmoid(z)

# 3. Kaikki 8 mahdollista 3-bittistä syöteparia (8x3-matriisi)
X = np.array([
    [0, 0, 0],
    [0, 0, 1],
    [0, 1, 0],
    [0, 1, 1],
    [1, 0, 0],
    [1, 0, 1],
    [1, 1, 0],
    [1, 1, 1]
])

b = 1.0

# --- Painojen mitoitus, kun b = 1.0 ---

# 3-syötteinen AND (NAND-periaatteella):
# Halutaan, että z kääntyy negatiiviseksi VAIN silloin, kun kaikki kolme ovat 1:
# - Jos kaksi ykköstä: 1.0 + 2*(-0.4) = +0.2 > 0
# - Jos kolme ykköstä: 1.0 + 3*(-0.4) = -0.2 < 0
w_and = np.array([-0.4, -0.4, -0.4])

# 3-syötteinen OR (NOR-periaatteella):
# Halutaan, että z kääntyy negatiiviseksi HETI kun yksikin syöte on 1:
# - Jos nollat: 1.0 + 0 = +1.0 > 0
# - Jos vähintään yksi ykkönen: 1.0 + 1*(-1.5) = -0.5 < 0
w_or = np.array([-1.5, -1.5, -1.5])


def check_gate(name, X, weights, bias):
    probs = neuron(X, weights, bias)
    # Koska painot ovat negatiiviset, z < 0 vastaa aktivoitumista (1)
    preds = (probs < 0.5).astype(int)

    print(f"=== 3-syötteinen {name}-portti (b = {bias}) ===")
    print("x1 x2 x3 |  z-arvo  | Sigmoid | Tulos")
    print("--------------------------------------")
    for (x1, x2, x3), prob, pred in zip(X, probs, preds):
        z = x1 * weights[0] + x2 * weights[1] + x3 * weights[2] + bias
        print(f" {x1}  {x2}  {x3}  |  {z:6.2f}  |  {prob:0.4f} |   {pred}")
    print()

check_gate("AND", X, w_and, b)
check_gate("OR", X, w_or, b)