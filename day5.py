import pandas as pd

# Load corrected IPL dataset
df = pd.read_csv(
    "data/processed/all_ipl_deliveries.csv",
    low_memory=False
)

print("NEW DATASET SHAPE:", df.shape)

print("UNIQUE MATCHES:", df["match_id"].nunique())

print("DUPLICATE ROWS:", df.duplicated().sum())
# STEP 6: HANDLE MISSING VALUES

clean_df = df.copy()

# Remove columns that are completely empty
clean_df = clean_df.dropna(axis=1, how="all")

print("\nDATASET AFTER REMOVING COMPLETELY EMPTY COLUMNS")
print(clean_df.shape)

# Save cleaned dataset
from pathlib import Path

Path("data/processed").mkdir(parents=True, exist_ok=True)

clean_df.to_csv(
    "data/processed/cleaned_ipl_deliveries.csv",
    index=False
)

print("\nCLEANED DATASET SAVED SUCCESSFULLY!")
# STEP 7: CORRECT DATA TYPES

# Convert start_date into datetime format
clean_df["start_date"] = pd.to_datetime(
    clean_df["start_date"],
    errors="coerce"
)

# Convert season into string format
clean_df["season"] = clean_df["season"].astype(str)

# Check updated data types
print("\nUPDATED DATA TYPES")
print(clean_df.dtypes)

# Save the updated cleaned dataset
clean_df.to_csv(
    "data/processed/cleaned_ipl_deliveries.csv",
    index=False
)

print("\nDATA TYPES CORRECTED!")