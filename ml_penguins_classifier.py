import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# 1. Loading and cleaning the data
url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/penguins.csv"
df = pd.read_csv(url).dropna()

# 2. Define the explanatory variables (X) and the target variable (y)
features = ["bill_length_mm", "bill_depth_mm", "flipper_length_mm", "body_mass_g"]
X = df[features]
y = df["species"]

# 3. Split into Training set (80%) and Test set (20%)
# stratify=y maintains the same proportions of the 3 species in both groups
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# 4. Create and train the model (Random Forest with 100 trees)
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# 5. Prediction on test data and evaluation
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

print(f"Test Accuracy: {accuracy:.2%}\n")
print("--- Classification Report ---")
print(classification_report(y_test, y_pred))

from sklearn.model_selection import cross_val_score

# 6. 5-Fold Cross-Validation on the entire dataset
cv_scores = cross_val_score(model, X, y, cv=5)
print(f"5-Fold CV Accuracy: {cv_scores.mean():.2%} (+/- {cv_scores.std():.2%})\n")

# 7. Feature Importance
print("--- Feature Importance ---")
for feature_name, importance in zip(features, model.feature_importances_):
    print(f"{feature_name:20s}: {importance:.2%}")