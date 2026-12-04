"""Cleans data/retail_raw.csv -> data/retail_clean.csv and loads it into SQLite (retail.db, table: sales)."""
import pandas as pd, sqlite3
df = pd.read_csv("data/retail_raw.csv")
log = {"raw_rows": len(df)}

# 1. whitespace + inconsistent text
df["Customer Name"] = df["Customer Name"].str.strip()
df["Segment"] = df["Segment"].str.strip().str.title()

# 2. exact duplicates
log["duplicates_removed"] = int(df.duplicated().sum())
df = df.drop_duplicates()

# 3. mixed date formats (YYYY-MM-DD and DD/MM/YYYY)
def parse(s):
    return pd.to_datetime(s, format="%d/%m/%Y") if "/" in s else pd.to_datetime(s, format="%Y-%m-%d")
for c in ["Order Date","Ship Date"]:
    df[c] = df[c].apply(parse)

# 4. missing Region -> recover from State (each state belongs to exactly one region)
state_region = df.dropna(subset=["Region"]).drop_duplicates("State").set_index("State")["Region"]
log["region_filled"] = int(df["Region"].isna().sum())
df["Region"] = df["Region"].fillna(df["State"].map(state_region))

# 5. missing Sales -> cannot guess; drop
log["rows_missing_sales_dropped"] = int(df["Sales"].isna().sum())
df = df.dropna(subset=["Sales"])

# 6. new columns
df["Year"] = df["Order Date"].dt.year
df["Month"] = df["Order Date"].dt.month
df["YearMonth"] = df["Order Date"].dt.strftime("%Y-%m")
df["Delivery Days"] = (df["Ship Date"] - df["Order Date"]).dt.days
df["Profit Margin %"] = (df["Profit"]/df["Sales"]*100).round(2)
df["Discount Band"] = pd.cut(df["Discount"],[-0.01,0,.2,.3,1],labels=["0%","1-20%","21-30%",">30%"]).astype(str)
log["clean_rows"] = len(df)

for c in ["Order Date","Ship Date"]: df[c] = df[c].dt.strftime("%Y-%m-%d")
df.to_csv("data/retail_clean.csv", index=False)
con = sqlite3.connect("retail.db"); df.to_sql("sales", con, if_exists="replace", index=False); con.close()
print(log)
