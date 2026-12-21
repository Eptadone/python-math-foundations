import pandas as pd

# Load the dataset directly from GitHub
url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/penguins.csv"
df = pd.read_csv(url)

# 1. Inspect the first 5 rows and the general structure
print("--- Prime 5 righe ---")
print(df.head())

print("\n--- Valori mancanti per colonna ---")
print(df.isna().sum())

# 2. Remove rows with missing values (NaN)
df_clean = df.dropna()

# 3. Calculate the mean body mass and bill length grouped by species ("species")
summary = df_clean.groupby("species")[["body_mass_g", "bill_length_mm", "flipper_length_mm"]].mean()

print("\n--- Medie morfologiche per specie ---")
print(summary.round(2))

df_clean = df_clean[(df_clean["species"] == "Gentoo") & (df_clean["sex"] == "FEMALE")]
body_mass_g = df_clean["body_mass_g"].std()
print(f"Deviazione standard della massa corporea per i pinguini Gentoo femmine: {body_mass_g:.2f}")