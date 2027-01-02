# Customer Churn Prediction
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

data = pd.DataFrame({
    "Age": [20, 30, 25, 40, 35, 28, 50, 45],
    "MonthlySpend": [20, 50, 30, 80, 70, 25, 100, 90],
    "MonthsActive": [2, 24, 5, 36, 30, 3, 48, 40],
    "Churn": [1, 0, 1, 0, 0, 1, 0, 0]
})

X = data.drop("Churn", axis=1)
y = data["Churn"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

print("Accuracy:", accuracy_score(y_test, predictions))
print(classification_report(y_test, predictions))