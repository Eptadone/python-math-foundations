import math

dati = [12, 15, 14, 18, 20, 17, 15]

media = sum(dati) / len(dati)
varianza = sum((x - media) ** 2 for x in dati) / len(dati)  # varianza campionaria/popolazione base
dev_std = math.sqrt(varianza)

print(f"Media: {media:.2f}")
print(f"Deviazione standard: {dev_std:.2f}")
