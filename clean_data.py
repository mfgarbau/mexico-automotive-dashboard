
from pathlib import Path
import pandas as pd


BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

# load csv
files = sorted(RAW_DIR.glob("*.csv"))

if not files:
    raise FileNotFoundError("No CSV files found in data/raw")

dataframes = []

for file in files:
    df_year = pd.read_csv(file, encoding="utf-8-sig")
    dataframes.append(df_year)
    print(f"Loaded: {file.name} ({len(df_year)} rows)")

# combine all years
df = pd.concat(dataframes, ignore_index=True)

# filter the study period
df = df[df["ANIO"].between(2016, 2026)].copy()

# create monthly dates
df["ID_MES"] = pd.to_numeric(df["ID_MES"], errors="coerce")
df["DATE"] = pd.to_datetime(
    dict(year=df["ANIO"], month=df["ID_MES"], day=1),
    errors="coerce"
)

# clean columns
text_columns = ["MARCA", "MODELO", "TIPO", "SEGMENTO", "ESTATUS"]

for col in text_columns:
    df[col] = df[col].astype("string").str.strip()

# production values
df["UNI_VEH"] = pd.to_numeric(df["UNI_VEH"], errors="coerce")

print("\nMissing values:")
print(df[["DATE", "MARCA", "UNI_VEH"]].isna().sum())

print("\nNegative production values:")
print((df["UNI_VEH"] < 0).sum())

print("\nDuplicate rows:")
print(df.duplicated().sum())

print("\nData status:")
print(df["ESTATUS"].value_counts(dropna=False))


df = df.drop_duplicates()


output_path = PROCESSED_DIR / "produccion_limpia.csv"
df.to_csv(output_path, index=False, encoding="utf-8-sig")

print("\nDataset saved successfully!")
print("Total rows:", len(df))
print("Years:", df["ANIO"].min(), "-", df["ANIO"].max())
print("Latest month:", df["DATE"].max())
print("File:", output_path)
