import pandas as pd

df1 = pd.read_csv(
    "Yukon_Sulphide_isotopes_public_20230117 (1).csv",
    encoding="cp1252"
)

df2 = pd.read_csv(
    "Yukon_Wrx_isotopes_public_20230117 (1).csv",
    encoding="cp1252"
)

isotope_ratios = ["PB206_204", "PB207_204", "PB208_204", "PB207_206", "PB208_206"]
categorical_vars = ["SOURCE", "MINERAL_PB", "DEPOSIT_NAME", "GEOL_UNIT", "MIN_PERIOD", "LOCALITY", "DEPOSIT_TYPE"]
full_vars = [*isotope_ratios, *categorical_vars]

df1 = df1.rename(columns={"DEPOSIT_SUBDIVISION":"LOCALITY", "DEPOSIT_TYPE3":"DEPOSIT_TYPE"})
df2 = df2.rename(columns={"PLUTON_AREA":"LOCALITY"})

df2["DEPOSIT_NAME"] = df2["GEOL_UNIT"].copy()
df2["DEPOSIT_TYPE"] = "Unknown"
df2["MIN_PERIOD"] = "Unknown"
df2["MINERAL_PB"] = "Unknown"

df1["SOURCE"] = "Yukon_Sulphide_isotopes_public_20230117 (1).csv"
df2["SOURCE"] = "Yukon_Wrx_isotopes_public_20230117 (1).csv"

frames = [df1, df2]

# Make isotope ratios numeric values
for df in frames:
    for col in isotope_ratios:
        df[col] = pd.to_numeric(df[col], errors="coerce")

# Use feldspar isotope ratios where regular ones are unavailable in wrx
for col in isotope_ratios:
        fscol = col.replace("PB","FSP")
        df2[fscol] = pd.to_numeric(df2[fscol], errors="coerce")        
        df2[col] = df2[col].fillna(df2[fscol])

for df in frames:

    df["PB207_206"] = df["PB207_206"].fillna(
         (df["PB207_204"] / df["PB206_204"]).round(3)
         )

    df["PB208_206"] = df["PB208_206"].fillna(
             (df["PB208_204"] / df["PB206_204"]).round(3)
             )

    for col in categorical_vars:
        df[col] = df[col].astype("string").str.strip()
        df[col] = df[col].replace("<Null>", pd.NA)

# Fall back on deposit type 2 if deposit type 3 is unknown in sulphide file
df1["DEPOSIT_TYPE2"] = df1["DEPOSIT_TYPE2"].astype("string").str.strip()
df1["DEPOSIT_TYPE2"] = df1["DEPOSIT_TYPE2"].replace("<Null>", pd.NA)
df1["DEPOSIT_TYPE"] = (
    df1["DEPOSIT_TYPE"]
    .fillna(df1["DEPOSIT_TYPE2"])
    .copy()
)

df1 = df1[full_vars]
df2 = df2[full_vars]
fdf = pd.concat([df1, df2], ignore_index=True)

for col in categorical_vars:
     fdf[col] = fdf[col].fillna("Unknown")

fdf.to_csv("data.csv", index=False)
# df1.to_csv("data1.csv", index=False)
# df2.to_csv("data2.csv", index=False)