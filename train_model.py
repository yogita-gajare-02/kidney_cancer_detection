import numpy as np
import joblib
from sklearn.ensemble import RandomForestClassifier

# Sample dataset (you can improve later with real dataset)
X = np.array([
    [45, 120, 1.2, 90],
    [50, 130, 1.8, 110],
    [60, 140, 2.5, 150],
    [35, 110, 1.0, 85],
    [70, 160, 3.0, 180],
    [55, 135, 2.0, 140]
])

y = np.array([0, 0, 1, 0, 1, 1])

model = RandomForestClassifier()
model.fit(X, y)

joblib.dump(model, "kidney_model.pkl")

print("Model created successfully!")