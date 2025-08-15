# Pandas: From Zero to Advanced (Practical Guide)

A concise, practical, end-to-end guide to mastering pandas for data analysis, cleaning, transformation, and time series.

-   Audience: Beginners → Advanced practitioners
-   Prereqs: Basic Python (lists, dicts, functions), NumPy familiarity is helpful

## Table of Contents

1. Setup and Installation
2. Core Objects: Series and DataFrame
3. Creating DataFrames
4. Inspecting and Summarizing Data
5. Indexing and Selection (loc/iloc/masks)
6. Adding/Assigning Columns and Rows
7. Handling Missing Data
8. Types and Conversion (numeric, datetime, categorical)
9. Vectorized Ops, Apply, Map, Transform
10. GroupBy (split–apply–combine)
11. Pivot, Melt, Stack/Unstack (Reshaping)
12. Merge/Join/Concat (Combining Data)
13. Dates, Times, and Time Series (Resample/Rolling)
14. String Operations
15. Categorical Data (memory & speed)
16. Input/Output (CSV, Excel, Parquet, SQL)
17. Performance Tips
18. Styling & Export for Reporting
19. Testing and Validation
20. Common Pitfalls and Gotchas
21. Mini Projects & Exercises
22. Quick Reference Cheat Sheet

---

## 1) Setup and Installation

Optional environment setup (PowerShell on Windows):

```powershell
py -m pip install --upgrade pip
py -m pip install "pandas[performance]" pyarrow fastparquet matplotlib jupyter
```

Import and version:

```python
import pandas as pd
pd.__version__
```

---

## 2) Core Objects: Series and DataFrame

-   Series: 1D labeled array (values + index)
-   DataFrame: 2D table of columns (each column is a Series)

```python
import pandas as pd

s = pd.Series([10, 20, 30], index=["a", "b", "c"])  # Series

df = pd.DataFrame({
    "name": ["Ana", "Ben", "Cat"],
    "age": [28, 34, 29]
})  # DataFrame
```

Indexes label rows and enable fast selection/joins. Index values don’t have to be unique (but unique simplifies many operations).

---

## 3) Creating DataFrames

Common patterns:

```python
import numpy as np

# From dict of lists/arrays
pd.DataFrame({"A": [1, 2], "B": [3, 4]})

# From list of dicts (flexible for missing keys)
rows = [{"A": 1, "B": 3}, {"A": 2}]  # B will be NaN in second row
pd.DataFrame(rows)

# From NumPy array
arr = np.arange(6).reshape(3, 2)
pd.DataFrame(arr, columns=["A", "B"])

# From CSV/Excel/Parquet
# pd.read_csv("data.csv")
# pd.read_excel("data.xlsx", sheet_name="Sheet1")
# pd.read_parquet("data.parquet")
```

Set index (optional):

```python
df = pd.DataFrame({"id": [101, 102], "val": [5.0, 6.0]}).set_index("id")
```

---

## 4) Inspecting and Summarizing Data

```python
df.head(3)       # first rows
df.tail(3)       # last rows
df.sample(5)     # random rows
df.shape         # (rows, cols)
df.columns       # column labels
df.index         # index labels

df.info()        # dtypes + non-null counts + memory
df.describe()    # numeric summary (use include="all" for mixed)

df.nunique()     # cardinalities
(df == 0).sum()  # count zeros per column
```

Memory quick check:

```python
df.memory_usage(deep=True).sum()
```

---

## 5) Indexing and Selection (loc/iloc/masks)

-   loc: label-based (index/column names)
-   iloc: position-based (integer positions)
-   mask: boolean selection

```python
# Column selection
s = df["age"]         # Series
df_sub = df[["name", "age"]]  # DataFrame

# Row selection by label
# df.loc[row_label, column_label]
df.loc[0]              # entire row with index label 0 (if 0 in index)
df.loc[0, "age"]
df.loc[0:5, ["name", "age"]]  # inclusive slice with labels

# Row selection by position
# df.iloc[row_pos, col_pos]
df.iloc[0]
df.iloc[0, 1]
df.iloc[0:5, :2]      # half-open slice by position

# Boolean masks
adults = df[df["age"] >= 18]
mask = df["name"].str.startswith("A")
df[mask]

# Query API (vectorized and readable)
df.query("age >= 18 and name.str.startswith('A')", engine="python")

# isin/between
choices = ["Ana", "Ben"]
df[df["name"].isin(choices)]
df[df["age"].between(18, 30, inclusive="both")]
```

Fast single-scalar access:

```python
df.at[0, "age"]  # label
df.iat[0, 1]      # position
```

Chained indexing warning: avoid `df[mask]["col"] = ...`; prefer `df.loc[mask, "col"] = ...`.

---

## 6) Adding/Assigning Columns and Rows

```python
# New column from calculation
df["age_plus_10"] = df["age"] + 10

# Assign with loc
df.loc[:, "is_adult"] = df["age"] >= 18

# Conditional assignment
mask = df["age"] < 18
df.loc[mask, "category"] = "minor"
df.loc[~mask, "category"] = "adult"

# Insert at position
df.insert(0, "row_num", range(len(df)))

# Appending rows (prefer concat for many rows)
new_row = {"name": "Dee", "age": 22}
df2 = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
```

To avoid SettingWithCopy, work on a copy when subsetting:

```python
subset = df.loc[df["age"] > 25, ["name", "age"]].copy()
```

---

## 7) Handling Missing Data

```python
df.isna().sum()                 # NaN counts
df.fillna({"age": df["age"].median(), "name": "Unknown"}, inplace=True)

# Drop rows/cols with missing
df.dropna(axis=0, how="any")   # drop rows with any NaN
df.dropna(axis=1, thresh=100)   # keep cols with >=100 non-NaN

# Interpolate numeric
s = pd.Series([1, None, 3, None, 5])
s.interpolate()                 # linear by default

# Forward/backward fill
df.sort_values("date", inplace=True)
df["value_ffill"] = df["value"].ffill()
df["value_bfill"] = df["value"].bfill()
```

---

## 8) Types and Conversion

```python
# To numeric (coerce errors to NaN)
pd.to_numeric(df["col"], errors="coerce")

# To datetime (handles formats)
pd.to_datetime(df["date"], errors="coerce", utc=True)

# Categorical (saves memory, speeds groupby/joins)
df["city"] = df["city"].astype("category")

# Nullable dtypes (capitalized)
df["score"] = df["score"].astype("Int64")    # supports NaN
df["flag"] = df["flag"].astype("boolean")     # supports <NA>
df["text"] = df["text"].astype("string")      # not object
```

---

## 9) Vectorized Ops, Apply, Map, Transform

Prefer vectorization to loops/apply:

```python
# Vectorized arithmetic aligns on index
df["x_plus_y"] = df["x"] + df["y"]

# Map values using dict/Series
map_dict = {"M": 1, "F": 0}
df["gender_id"] = df["gender"].map(map_dict)

# apply: row/column-wise Python function (slower than vectorized)
df["len_name"] = df["name"].apply(len)

# transform: returns aligned Series; useful in groupby context
z = (df["value"] - df["value"].mean()) / df["value"].std()
df["z_value"] = z
```

If you must use Python functions, consider `numba`/`cython` or `.apply` only on small data.

---

## 10) GroupBy (split–apply–combine)

```python
g = df.groupby("category")

# Aggregation
g.agg({
    "value": ["count", "mean", "median", "std"],
    "age": "max"
})

# Named aggregations
df.groupby("category").agg(
    value_mean=("value", "mean"),
    age_max=("age", "max")
)

# Transform (broadcast to original shape)
df["value_z_in_group"] = df.groupby("category")["value"].transform(
    lambda s: (s - s.mean()) / s.std(ddof=0)
)

# Filter groups (keep groups meeting condition)
df_filtered = df.groupby("category").filter(lambda g: len(g) >= 10)
```

Multi-key groupby:

```python
df.groupby(["city", "category"]).value.mean().unstack("category")
```

---

## 11) Pivot, Melt, Stack/Unstack (Reshaping)

```python
# Pivot: long -> wide (unique index/columns)
wide = df.pivot(index="date", columns="city", values="value")

# Pivot table: allows agg and duplicates
pt = pd.pivot_table(df, index="date", columns="city", values="value", aggfunc="mean")

# Melt: wide -> long
long = wide.reset_index().melt(id_vars="date", var_name="city", value_name="value")

# Stack/Unstack with MultiIndex
stacked = pt.stack()         # columns -> inner row index
unstacked = stacked.unstack()  # reverse
```

---

## 12) Merge/Join/Concat (Combining Data)

```python
# SQL-style merge on columns
pd.merge(df1, df2, on="id", how="inner")        # inner/left/right/outer
pd.merge(df1, df2, left_on="id1", right_on="id2", how="left")

# Join on index
df1.join(df2, how="left")

# Concat vertically (stack rows)
pd.concat([df_a, df_b], axis=0, ignore_index=True)

# Concat horizontally (add columns by index alignment)
pd.concat([df_left, df_right], axis=1)
```

Check duplicates and keys before merging to avoid duplicate row explosion:

```python
assert df1["id"].is_unique
```

---

## 13) Dates, Times, and Time Series

```python
# Create date ranges
dates = pd.date_range("2024-01-01", periods=7, freq="D")

# Set/convert to datetime index
s = pd.Series(range(7), index=dates)

# Slicing by time is label-friendly
s["2024-01"]      # all of January
s["2024-01-03":"2024-01-05"]

# Resample (downsample/upsample)
daily = s.resample("D").sum()
monthly = s.resample("M").sum()  # month-end

# Rolling window
s_rolling = s.rolling(window=3).mean()

# Timezone handling
dt = pd.to_datetime(df["timestamp"], utc=True).dt.tz_convert("US/Eastern")
```

Common frequencies: D (day), W (week), M (month end), MS (month start), Q, A (year end), H, T/min, S.

---

## 14) String Operations

Vectorized `.str` accessor:

```python
df["email_domain"] = df["email"].str.split("@").str[-1]
df["clean_name"] = (df["name"].str.strip()
                                  .str.title()
                                  .str.replace(r"\s+", " ", regex=True))

# Contains/startswith with regex
df[df["note"].str.contains(r"\berror\b", case=False, na=False, regex=True)]
```

---

## 15) Categorical Data

```python
# Convert to category
df["tier"] = df["tier"].astype("category")

# Order categories for comparisons
cat = pd.Categorical(df["tier"], categories=["low", "med", "high"], ordered=True)
df["tier"] = cat

# Memory savings
before = df.memory_usage(deep=True).sum()
df["city"] = df["city"].astype("category")
after = df.memory_usage(deep=True).sum()
reduction_mb = (before - after) / (1024**2)
```

---

## 16) Input/Output (CSV, Excel, Parquet, SQL)

```python
# CSV
pd.read_csv("data.csv", dtype={"id": "Int64"}, parse_dates=["date"], na_values=["", "NA"])  # reading

df.to_csv("out.csv", index=False)

# Excel
pd.read_excel("file.xlsx", sheet_name=0)
df.to_excel("out.xlsx", sheet_name="Sheet1", index=False)

# Parquet (fast, typed, compressed) – needs pyarrow or fastparquet
pd.read_parquet("data.parquet")
df.to_parquet("out.parquet", index=False)

# SQL (requires SQLAlchemy and DB driver)
# from sqlalchemy import create_engine
# engine = create_engine("sqlite:///example.db")
# pd.read_sql("SELECT * FROM users", engine)
# df.to_sql("users", engine, if_exists="replace", index=False)

# Chunked reading for large files
for chunk in pd.read_csv("big.csv", chunksize=200_000):
    process(chunk)
```

---

## 17) Performance Tips

-   Prefer vectorized operations over loops and `.apply`.
-   Use `categorical`, `Int64`, `string` dtypes for memory control.
-   Read only needed columns: `usecols=[...]` in `read_csv`.
-   Use efficient storage: Parquet over CSV when possible.
-   Avoid object dtype for numbers; convert with `to_numeric`.
-   Use `df.eval()` / `df.query()` for readable, often faster expressions.
-   Profile memory and time; sample large data with `sample(frac=...)`.
-   When merging, ensure keys are unique (or deduplicate first).

```python
# eval/query example (simple arithmetic/boolean only)
df.eval("z = x + y")
df.query("x > 0 and y < 10")
```

---

## 18) Styling & Export for Reporting

Interactive/Jupyter rendering:

```python
df.style.background_gradient(cmap="Blues").format({"rate": "{:.2%}"})
```

Export styled HTML:

```python
html = df.style.format("{:.2f}").to_html()
with open("report.html", "w", encoding="utf-8") as f:
    f.write(html)
```

---

## 19) Testing and Validation

```python
# Invariants
assert (df["age"] >= 0).all()
assert df["id"].is_unique

# Equality tests (unit tests)
from pandas.testing import assert_frame_equal, assert_series_equal
assert_frame_equal(df_actual.sort_index(axis=1), df_expected.sort_index(axis=1))
```

Schema-like checks (lightweight):

```python
expected_cols = {"id", "name", "age"}
assert set(df.columns) >= expected_cols
```

---

## 20) Common Pitfalls and Gotchas

-   Chained indexing (`df[mask]["col"] = v`) can silently fail → use `loc`.
-   Mixing timezones without explicit conversion leads to errors → standardize to UTC.
-   Merging on non-unique keys can balloon rows → validate uniqueness.
-   `object` dtype slows operations → convert to `string`, numeric, datetime, or `category`.
-   Beware `inplace=True` does not always improve performance; prefer assignment to new objects for clarity.

---

## 21) Mini Projects & Exercises

1. Sales analysis

-   Read `sales.csv` (date, shop, product, qty, price)
-   Compute revenue, daily resample, monthly pivot by product
-   Top 3 products by revenue per month (groupby + agg + sort_values)

2. Customer churn features

-   Merge `customers.csv` and `events.csv` on `customer_id`
-   Compute last activity date, 30d activity rolling counts
-   Flag churned customers with no activity in last 60 days

3. Data cleaning pipeline

-   Read messy CSV, standardize column names, trim strings, fix types
-   Fill missing via median/mode/ffill, validate schema, export Parquet

4. Time series trend

-   Create daily ranges, simulate noise, compute 7-day rolling mean
-   Plot raw vs rolling (matplotlib)

---

## 22) Quick Reference Cheat Sheet

-   Select columns: `df[["col1", "col2"]]`
-   Filter rows: `df[df["col"] > 0]` or `df.query("col > 0")`
-   Assign: `df.loc[mask, "col"] = value`
-   GroupBy: `df.groupby("key").agg({"x": "mean"})`
-   Pivot: `df.pivot(index="i", columns="j", values="v")`
-   Melt: `pd.melt(df, id_vars=[...], var_name=..., value_name=...)`
-   Merge: `pd.merge(left, right, on="key", how="left")`
-   Concat: `pd.concat([a, b], axis=0, ignore_index=True)`
-   Dates: `pd.to_datetime(s)`, `df.resample("M").sum()`
-   Missing: `df.fillna(value)`, `df.dropna()`
-   Types: `astype("Int64"|"string"|"category")`, `to_numeric`, `to_datetime`
-   Save: `df.to_parquet("file.parquet")`, `df.to_csv("file.csv", index=False)`

---

Need a notebook version or sample datasets added here? Ask and a starter notebook/CSV can be generated in this folder.
