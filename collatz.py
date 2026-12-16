# Versione mia segue versione affinata
# import numpy as np non necessario importare
# n = int(input("Enter a number: "))
# cont = 0
# while n > 1:
    # if n % 2 == 0:
        # n = n / 2 invece di / usare // per divisione intera
    # else:
        # n = 3 * n + 1
    # cont += 1
# print(f"The number of steps is: {cont}") 
# usare sequence e append per stampare lista#


n = int(input("Enter a positive integer: "))
steps = 0
sequence = [n]

while n > 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
    sequence.append(n)
    steps += 1

print(f"Sequence: {sequence}")
print(f"Number of steps: {steps}")
print(f"Max value reached: {max(sequence)}")