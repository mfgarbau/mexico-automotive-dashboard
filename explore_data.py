
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

df = pd.read_csv(
    BASE_DIR / "data" / "processed" / "produccion_limpia.csv"
)

print("\nDATASET INFORMATION")
print(df.info())

# Total production by year
annual = df.groupby("ANIO")["UNI_VEH"].sum()

print("\nANNUAL VEHICLE PRODUCTION")
print(annual.to_string())

# Production by manufacturer
brands = (
    df.groupby("MARCA")["UNI_VEH"]
    .sum()
    .sort_values(ascending=False)
)

print("\nTOP 10 MANUFACTURERS")
print(brands.head(10).to_string())

# Monthly data coverage
coverage = df.groupby("ANIO")["ID_MES"].nunique()

print("\nMONTHS AVAILABLE PER YEAR")
print(coverage.to_string())
