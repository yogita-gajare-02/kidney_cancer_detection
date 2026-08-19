import joblib
from sklearn.ensemble import RandomForestClassifier

# ---------------- SAMPLE DATA (9 FEATURES) ----------------
# [Age, Gender, Hemoglobin, Creatinine, Urea, RBC, WBC, Platelets, BP]

X = [
    [45, 1, 13.5, 1.2, 40, 4.5, 7000, 250000, 120],
    [60, 0, 10.2, 2.0, 60, 3.8, 11000, 180000, 140],
    [30, 1, 14.0, 0.9, 35, 5.0, 6000, 300000, 110],
    [55, 0, 9.5, 2.5, 70, 3.5, 12000, 160000, 150]
]

y = [0, 1, 0, 1]   # 0 = Normal, 1 = Risk

# ---------------- MODEL ----------------
model = RandomForestClassifier()
model.fit(X, y)

# ---------------- SAVE MODEL ----------------
joblib.dump(model, "kidney_model.pkl")

print("✅ Updated 9-feature Blood Model Saved!")