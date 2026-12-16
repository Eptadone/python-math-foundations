import random


def simulate_dice(num_rolls: int) -> dict:
    results = {i: 0 for i in range(2, 13)}
    for _ in range(num_rolls):
        roll1 = random.randint(1, 6)
        roll2 = random.randint(1, 6)
        results[roll1 + roll2] += 1
    return results


N = 100_000
results = simulate_dice(N)
for total, count in results.items():
    print(f"Total: {total:2d}, Count: {count:5d}, Probability: {count / N:.2%}")  