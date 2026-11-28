
import pandas as pd

from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    classification_report
)
from sklearn.dummy import DummyClassifier

# STEP 1: Load datasets

train_df = pd.read_csv("data/processed/train_data.csv")
test_df = pd.read_csv("data/processed/test_data.csv")

# STEP 2: Select features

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

# STEP 3: Create Decision Tree

model = DecisionTreeClassifier(
    max_depth=3,
    min_samples_leaf=20,
    random_state=42
)

# STEP 4: Train model

model.fit(X_train, y_train)

print("DECISION TREE MODEL TRAINED!")

# STEP 5: Make predictions

y_pred = model.predict(X_test)

# STEP 6: Calculate accuracy

accuracy = accuracy_score(y_test, y_pred)

print("\nDECISION TREE ACCURACY:")
print(accuracy * 100, "%")

# STEP 7: Confusion matrix

print("\nCONFUSION MATRIX:")
print(confusion_matrix(y_test, y_pred, labels=[0, 1]))

# STEP 8: Classification report

print("\nCLASSIFICATION REPORT:")

print(classification_report(
    y_test,
    y_pred,
    labels=[0, 1],
    target_names=["Team 2 Wins", "Team 1 Wins"],
    zero_division=0
))

# STEP 9: Prediction counts

print("\nPREDICTION COUNTS:")
print(pd.Series(y_pred).value_counts().sort_index())

# STEP 10: Baseline comparison

baseline = DummyClassifier(strategy="most_frequent")
baseline.fit(X_train, y_train)

baseline_predictions = baseline.predict(X_test)

print("\nBASELINE ACCURACY:")
print(
    accuracy_score(y_test, baseline_predictions) * 100,
    "%"
)
