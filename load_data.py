import pandas as pd
from app.database import engine

df = pd.read_csv("data/zip_code_database.csv")

# Rename columns
df = df.rename(
    columns={
        "zip": "zip_code",
        "type": "zip_type",
        "irs_estimated_population": "population"
    }
)

# Keep only columns that exist in the model
df = df[
    [
        "zip_code",
        "zip_type",
        "primary_city",
        "state",
        "county",
        "country",
        "latitude",
        "longitude",
        "timezone",
        "population"
    ]
]

print(df.head())

df.to_sql(
    "zip_codes",
    engine,
    if_exists="append",
    index=False
)

print("ZIP Data Loaded Successfully")