import joblib
import pandas as pd
import numpy as np

from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    classification_report
)

# Step 1: Load datasets
train_df = pd.read_csv("data/processed/train_data.csv")
test_df = pd.read_csv("data/processed/test_data.csv")

print("TRAINING DATA SHAPE:", train_df.shape)
print("TESTING DATA SHAPE:", test_df.shape)

# Step 2: Select input features
feature_columns = [
    "team1_matches_before",
    "team2_matches_before",
    "team1_win_rate_before",
    "team2_win_rate_before",
    "team1_h2h_win_rate_before",
    "team1_win_rate_advantage",
    "team1_recent_form_5",
    "team2_recent_form_5"
]

X_train = train_df[feature_columns]
y_train = train_df["target"]

X_test = test_df[feature_columns]
y_test = test_df["target"]

# Step 3: Create Logistic Regression pipeline
model = Pipeline([
    ("scaler", StandardScaler()),
    ("logistic_regression", LogisticRegression(max_iter=1000))
])

# Step 4: Train the model
model.fit(X_train, y_train)

print("\nLOGISTIC REGRESSION MODEL TRAINED!")

# Step 5: Make predictions
y_pred = model.predict(X_test)

# Step 6: Calculate accuracy
accuracy = accuracy_score(y_test, y_pred)

print("\nMODEL ACCURACY:")
print(accuracy * 100, "%")

# Step 7: Confusion matrix
cm = confusion_matrix(y_test, y_pred, labels=[0, 1])

print("\nCONFUSION MATRIX:")
print(cm)

# Step 8: Classification report
print("\nCLASSIFICATION REPORT:")
print(classification_report(
    y_test,
    y_pred,
    labels=[0, 1],
    target_names=["Team 2 Wins", "Team 1 Wins"],
    zero_division=0
))

print("\nACTUAL TESTING RESULTS:")
print(y_test.value_counts().sort_index())

print("\nMODEL PREDICTION COUNTS:")
print(pd.Series(y_pred).value_counts().sort_index())

print("\nPREDICTION PROBABILITIES:")
probabilities = model.predict_proba(X_test)
print(probabilities[:10])

print("\nFEATURE SUMMARY:")

print(train_df[feature_columns].describe())

print("\nFIRST 10 TRAINING ROWS:")

print(
    train_df[
        feature_columns + ["target"]
    ].head(10)
)

print("\nCORRELATION WITH TARGET:")

print(
    train_df[
        feature_columns + ["target"]
    ].corr()["target"]
)
model.fit(X_train, y_train)
# Save trained Logistic Regression model

joblib.dump(
    model,
    "data/processed/logistic_model.pkl"
)

print("MODEL SAVED SUCCESSFULLY!")

