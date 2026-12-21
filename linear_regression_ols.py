import numpy as np

rng = np.random.default_rng(seed=42)
n_samples = 1_000

# Generate two independent variables x1 and x2
x1 = rng.uniform(0, 10, size=n_samples)
x2 = rng.uniform(-5, 5, size=n_samples)
noise = rng.normal(loc=0.0, scale=0.5, size=n_samples)

# Vector target y (Real values : beta_0 = 3.5, beta_1 = 2.0, beta_2 = -1.5)
y = 3.5 + 2.0 * x1 - 1.5 * x2 + noise

# Construct the design matrix X of dimension (1000,3)  by concatenating a column of 1s (for the intercept) with x1 and x2
X = np.column_stack([np.ones(n_samples), x1, x2])

# Compute the OLS estimator beta_hat using the formula: beta_hat = (X^T * X)^(-1) * X^T * y
XtX_inv = np.linalg.inv(X.T @ X)

# Compute predicted values y_hat using the formula: y_pred = X * beta_hat
beta_hat = XtX_inv @ X.T @ y
y_pred = X @ beta_hat

# Compute RMSE (Root Mean Squared Error) using the formula: RMSE = sqrt(mean((y - y_pred)^2))
rmse = np.sqrt(np.mean((y - y_pred) ** 2))

# Print the estimated values in beta_hat and the RMSE
print(f"Estimated coefficients (beta_hat): {np.round(beta_hat, 4)}")
print(f"Root Mean Squared Error (RMSE): {rmse:.4f}")

# Equivalent to the above, we can also compute the coefficients using the np.linalg.lstsq function
print(f"Intercept (beta_0): {beta_hat[0]:.4f}")
print(f"Slope x1  (beta_1): {beta_hat[1]:.4f}")
print(f"Slope x2  (beta_2): {beta_hat[2]:.4f}")