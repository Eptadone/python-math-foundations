import numpy as np

# Generiamo 1.000.000 di punti casuali nel quadrato [0, 1] x [0, 1]
rng = np.random.default_rng(seed=42)
N = 1_000_000
x = rng.random(N)
y = rng.random(N)

# Contiamo quanti cadono nel quarto di cerchio di raggio 1 (x^2 + y^2 <= 1)
dentro_cerchio = (x**2 + y**2) <= 1
pi_stimato = 4 * np.mean(dentro_cerchio)

print(f"Stima di Pi greco con {N} punti: {pi_stimato:.6f}")
