import os
import pickle
import pandas as pd
import matplotlib.pyplot as plt
import tensorflow as tf

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# =====================================================
# Load Dataset
# =====================================================

df = pd.read_csv("blood_dataset/blood_data.csv")

print("\nFirst 5 Records:\n")
print(df.head())

print("\nDataset Shape:", df.shape)

# =====================================================
# Encode Categorical Columns
# =====================================================

df["Gender"] = df["Gender"].map({
    "Male": 1,
    "Female": 0
})

df["Diagnosis"] = df["Diagnosis"].map({
    "Normal": 0,
    "Tumor": 1
})

# =====================================================
# Split Features and Labels
# =====================================================

X = df.drop("Diagnosis", axis=1)

y = df["Diagnosis"]

# =====================================================
# Train-Test Split
# =====================================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# =====================================================
# Feature Scaling
# =====================================================

scaler = StandardScaler()

X_train = scaler.fit_transform(X_train)

X_test = scaler.transform(X_test)

# Save Scaler

os.makedirs("models", exist_ok=True)

with open("models/scaler.pkl", "wb") as f:
    pickle.dump(scaler, f)

print("\nScaler Saved Successfully!")

# =====================================================
# Build ANN Model
# =====================================================

model = tf.keras.Sequential([

    tf.keras.layers.Input(shape=(X_train.shape[1],)),

    tf.keras.layers.Dense(64, activation="relu"),

    tf.keras.layers.Dropout(0.3),

    tf.keras.layers.Dense(32, activation="relu"),

    tf.keras.layers.Dropout(0.2),

    tf.keras.layers.Dense(16, activation="relu"),

    tf.keras.layers.Dense(1, activation="sigmoid")

])

# =====================================================
# Compile Model
# =====================================================

model.compile(

    optimizer="adam",

    loss="binary_crossentropy",

    metrics=["accuracy"]

)

model.summary()

# =====================================================
# Early Stopping
# =====================================================

early_stop = tf.keras.callbacks.EarlyStopping(

    monitor="val_loss",

    patience=10,

    restore_best_weights=True

)

# =====================================================
# Train Model
# =====================================================

history = model.fit(

    X_train,

    y_train,

    validation_split=0.2,

    epochs=100,

    batch_size=32,

    callbacks=[early_stop],

    verbose=1

)

# =====================================================
# Evaluate Model
# =====================================================

loss, accuracy = model.evaluate(X_test, y_test, verbose=0)

print("\n======================================")

print("Blood ANN Accuracy :", round(accuracy * 100, 2), "%")

print("======================================")

# =====================================================
# Predictions
# =====================================================

y_pred = model.predict(X_test)

y_pred = (y_pred > 0.5).astype(int)

print("\nConfusion Matrix:\n")

print(confusion_matrix(y_test, y_pred))

print("\nClassification Report:\n")

print(classification_report(y_test, y_pred))

# =====================================================
# Save Model
# =====================================================

model.save("models/blood_ann.keras")

print("\nBlood ANN Model Saved Successfully!")

# =====================================================
# Plot Accuracy
# =====================================================

plt.figure(figsize=(8,5))

plt.plot(history.history["accuracy"], label="Training Accuracy")

plt.plot(history.history["val_accuracy"], label="Validation Accuracy")

plt.title("Blood ANN Accuracy")

plt.xlabel("Epoch")

plt.ylabel("Accuracy")

plt.legend()

plt.grid(True)

plt.savefig("blood_accuracy.png")
plt.close()

# =====================================================
# Plot Loss
# =====================================================

plt.figure(figsize=(8,5))

plt.plot(history.history["loss"], label="Training Loss")

plt.plot(history.history["val_loss"], label="Validation Loss")

plt.title("Blood ANN Loss")

plt.xlabel("Epoch")

plt.ylabel("Loss")

plt.legend()

plt.grid(True)

plt.savefig("blood_loss.png")
plt.close()