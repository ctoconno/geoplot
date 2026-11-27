import pandas as pd

df = pd.read_csv(
    "Yukon_Sulphide_isotopes_public_20230117 (1).csv",
    encoding="cp1252"
)

for col in ["PB206_204", "PB207_204", "PB208_204", "PB207_206", "PB208_206"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

for col in ["MINERAL_PB", "DEPOSIT_NAME", "GEOL_UNIT", "MIN_PERIOD", "DEPOSIT_SUBDIVISION"]:
    df[col] = df[col].astype("string").str.strip()
    df[col] = df[col].replace("<Null>", pd.NA)

df["DEPOSIT_TYPE"] = (
    df["DEPOSIT_TYPE3"]
    .fillna(df["DEPOSIT_TYPE2"])
    .fillna("Unknown")
    .copy()
)

df = df[["PB206_204", "PB207_204", "PB208_204", "PB207_206", "PB208_206", "MINERAL_PB", "DEPOSIT_NAME", "GEOL_UNIT", "MIN_PERIOD", "DEPOSIT_SUBDIVISION"]]

# Replace other missing categories
df["DEPOSIT_NAME"] = df["DEPOSIT_NAME"].fillna("Unknown")
df["GEOL_UNIT"] = df["GEOL_UNIT"].fillna("Unknown")

df = df.rename(columns={"DEPOSIT_SUBDIVISION":"LOCALITY"})

df.to_csv("data.csv", index=False)

# df2 = pd.read_csv(
#     "Yukon_Sulphide_isotopes_public_20230117 (1).csv",
#     encoding="cp1252"
# )