import numpy as np

rng = np.random.default_rng(seed=42)
n_particles = 10_000
n_steps = 1_000

# Generate a matrix (10000, 1000) with values (-1 or +1)
steps = rng.choice([-1, 1], size=(n_particles, n_steps))

# Compute the cumulative sum trajectories along the steps axis 
trajectories = np.cumsum(steps, axis=1)

# Extract the final positions of the last column of matrix 
final_positions = trajectories[:, -1]

# Compute the mean and standard deviation of the final positions
mean_final_position = np.mean(final_positions)
std_final_position = np.std(final_positions)
n_positions_over_50 = np.sum(np.abs(final_positions) > 50)


print(f"Mean final position: {mean_final_position:.4f} (theoretical: 0.0000)")
print(f"Standard deviation of final positions: {std_final_position:.4f} (theoretical: {np.sqrt(n_steps):.4f})")
print(f"Particles beyond |50|: {n_positions_over_50} ({n_positions_over_50 / n_particles:.2%})")