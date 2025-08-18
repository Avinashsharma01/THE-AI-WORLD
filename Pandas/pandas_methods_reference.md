# Pandas Most Used Methods - Quick Reference

A concise reference of the most commonly used pandas methods with short definitions.

## DataFrame/Series Creation

| Method                            | Definition                                    |
| --------------------------------- | --------------------------------------------- |
| `pd.DataFrame(data)`              | Create DataFrame from dict, list, array, etc. |
| `pd.Series(data)`                 | Create Series from list, array, scalar        |
| `pd.read_csv(file)`               | Read CSV file into DataFrame                  |
| `pd.read_excel(file)`             | Read Excel file into DataFrame                |
| `pd.read_json(file)`              | Read JSON file into DataFrame                 |
| `pd.read_sql(query, conn)`        | Read SQL query into DataFrame                 |
| `pd.read_parquet(file)`           | Read Parquet file into DataFrame              |
| `pd.date_range(start, end, freq)` | Generate date range                           |

## DataFrame/Series Properties

| Method              | Definition                   |
| ------------------- | ---------------------------- |
| `df.shape`          | Dimensions (rows, columns)   |
| `df.size`           | Total number of elements     |
| `df.columns`        | Column labels                |
| `df.index`          | Row labels                   |
| `df.dtypes`         | Data types of columns        |
| `df.info()`         | Concise summary of DataFrame |
| `df.describe()`     | Statistical summary          |
| `df.memory_usage()` | Memory usage of each column  |

## Data Inspection

| Method              | Definition                         |
| ------------------- | ---------------------------------- |
| `df.head(n)`        | First n rows (default 5)           |
| `df.tail(n)`        | Last n rows (default 5)            |
| `df.sample(n)`      | Random n rows                      |
| `df.nunique()`      | Number of unique values per column |
| `df.value_counts()` | Count unique values                |
| `df.unique()`       | Unique values in Series            |
| `df.duplicated()`   | Boolean mask of duplicate rows     |

## Data Selection and Indexing

| Method                  | Definition                            |
| ----------------------- | ------------------------------------- |
| `df['col']`             | Select single column (returns Series) |
| `df[['col1', 'col2']]`  | Select multiple columns               |
| `df.loc[row, col]`      | Label-based selection                 |
| `df.iloc[row, col]`     | Position-based selection              |
| `df.at[row, col]`       | Fast scalar access by label           |
| `df.iat[row, col]`      | Fast scalar access by position        |
| `df.query('condition')` | Filter rows using query string        |
| `df[df.col > value]`    | Boolean indexing                      |

## Data Filtering and Conditions

| Method                    | Definition                         |
| ------------------------- | ---------------------------------- |
| `df.isin(values)`         | Check if values are in DataFrame   |
| `df.between(left, right)` | Check if values are between bounds |
| `df.isna()`               | Detect missing values              |
| `df.notna()`              | Detect non-missing values          |
| `df.duplicated()`         | Mark duplicate rows                |
| `df.drop_duplicates()`    | Remove duplicate rows              |

## Data Modification

| Method                  | Definition              |
| ----------------------- | ----------------------- |
| `df.drop(labels, axis)` | Drop rows or columns    |
| `df.rename(columns)`    | Rename columns or index |
| `df.set_index(col)`     | Set column as index     |
| `df.reset_index()`      | Reset index to default  |
| `df.sort_values(by)`    | Sort by column values   |
| `df.sort_index()`       | Sort by index           |
| `df.reindex(index)`     | Reindex with new labels |

## Missing Data Handling

| Method                 | Definition                            |
| ---------------------- | ------------------------------------- |
| `df.fillna(value)`     | Fill missing values                   |
| `df.dropna()`          | Drop rows/columns with missing values |
| `df.interpolate()`     | Interpolate missing values            |
| `df.ffill()`           | Forward fill missing values           |
| `df.bfill()`           | Backward fill missing values          |
| `df.replace(old, new)` | Replace values                        |

## Data Type Conversion

| Method                      | Definition                      |
| --------------------------- | ------------------------------- |
| `df.astype(dtype)`          | Convert data types              |
| `pd.to_numeric(series)`     | Convert to numeric              |
| `pd.to_datetime(series)`    | Convert to datetime             |
| `pd.to_categorical(series)` | Convert to categorical          |
| `df.convert_dtypes()`       | Convert to best possible dtypes |

## Aggregation and Statistics

| Method         | Definition                 |
| -------------- | -------------------------- |
| `df.sum()`     | Sum of values              |
| `df.mean()`    | Mean of values             |
| `df.median()`  | Median of values           |
| `df.std()`     | Standard deviation         |
| `df.var()`     | Variance                   |
| `df.min()`     | Minimum values             |
| `df.max()`     | Maximum values             |
| `df.count()`   | Count non-null values      |
| `df.agg(func)` | Apply aggregation function |

## GroupBy Operations

| Method                    | Definition                       |
| ------------------------- | -------------------------------- |
| `df.groupby(by)`          | Group DataFrame by columns       |
| `grouped.agg(func)`       | Apply aggregation to groups      |
| `grouped.transform(func)` | Transform values within groups   |
| `grouped.filter(func)`    | Filter groups based on condition |
| `grouped.apply(func)`     | Apply function to each group     |
| `grouped.size()`          | Size of each group               |
| `grouped.get_group(name)` | Get specific group               |

## Reshaping and Pivoting

| Method                             | Definition                              |
| ---------------------------------- | --------------------------------------- |
| `df.pivot(index, columns, values)` | Reshape data (pivot longer to wider)    |
| `pd.pivot_table()`                 | Create pivot table with aggregation     |
| `df.melt(id_vars, value_vars)`     | Unpivot (wide to long format)           |
| `df.stack()`                       | Stack columns to index (wide to long)   |
| `df.unstack()`                     | Unstack index to columns (long to wide) |
| `df.transpose()` or `df.T`         | Transpose DataFrame                     |

## Merging and Joining

| Method                      | Definition                           |
| --------------------------- | ------------------------------------ |
| `pd.merge(left, right, on)` | Merge DataFrames                     |
| `df.join(other)`            | Join DataFrames on index             |
| `pd.concat([df1, df2])`     | Concatenate DataFrames               |
| `df.append(other)`          | Append rows (deprecated, use concat) |
| `df.combine_first(other)`   | Combine with another DataFrame       |

## String Operations

| Method                          | Definition                         |
| ------------------------------- | ---------------------------------- |
| `series.str.len()`              | Length of strings                  |
| `series.str.lower()`            | Convert to lowercase               |
| `series.str.upper()`            | Convert to uppercase               |
| `series.str.title()`            | Convert to title case              |
| `series.str.strip()`            | Remove leading/trailing whitespace |
| `series.str.replace(old, new)`  | Replace substring                  |
| `series.str.contains(pattern)`  | Check if contains pattern          |
| `series.str.startswith(prefix)` | Check if starts with prefix        |
| `series.str.endswith(suffix)`   | Check if ends with suffix          |
| `series.str.split(delimiter)`   | Split strings                      |
| `series.str.extract(pattern)`   | Extract groups from regex          |

## DateTime Operations

| Method                       | Definition             |
| ---------------------------- | ---------------------- |
| `series.dt.date`             | Extract date part      |
| `series.dt.time`             | Extract time part      |
| `series.dt.year`             | Extract year           |
| `series.dt.month`            | Extract month          |
| `series.dt.day`              | Extract day            |
| `series.dt.hour`             | Extract hour           |
| `series.dt.minute`           | Extract minute         |
| `series.dt.second`           | Extract second         |
| `series.dt.dayofweek`        | Day of week (0=Monday) |
| `series.dt.strftime(format)` | Format as string       |

## Time Series Operations

| Method               | Definition                    |
| -------------------- | ----------------------------- |
| `df.resample(rule)`  | Resample time series data     |
| `df.rolling(window)` | Rolling window calculations   |
| `df.expanding()`     | Expanding window calculations |
| `df.shift(periods)`  | Shift index by periods        |
| `df.diff()`          | Calculate differences         |
| `df.pct_change()`    | Calculate percentage change   |

## Apply and Transform

| Method                     | Definition                           |
| -------------------------- | ------------------------------------ |
| `df.apply(func, axis)`     | Apply function along axis            |
| `df.applymap(func)`        | Apply function element-wise          |
| `series.map(dict_or_func)` | Map values using dict or function    |
| `df.transform(func)`       | Transform values (same shape output) |
| `df.pipe(func)`            | Apply function to entire DataFrame   |

## File I/O and Export

| Method                   | Definition            |
| ------------------------ | --------------------- |
| `df.to_csv(file)`        | Write to CSV file     |
| `df.to_excel(file)`      | Write to Excel file   |
| `df.to_json(file)`       | Write to JSON file    |
| `df.to_sql(table, conn)` | Write to SQL database |
| `df.to_parquet(file)`    | Write to Parquet file |
| `df.to_html(file)`       | Write to HTML file    |
| `df.to_pickle(file)`     | Write to pickle file  |

## Categorical Data

| Method                            | Definition         |
| --------------------------------- | ------------------ |
| `series.cat.categories`           | Get categories     |
| `series.cat.codes`                | Get category codes |
| `series.cat.add_categories()`     | Add new categories |
| `series.cat.remove_categories()`  | Remove categories  |
| `series.cat.reorder_categories()` | Reorder categories |
| `series.cat.set_categories()`     | Set categories     |

## Data Validation and Testing

| Method                             | Definition                              |
| ---------------------------------- | --------------------------------------- |
| `pd.testing.assert_frame_equal()`  | Assert DataFrames are equal             |
| `pd.testing.assert_series_equal()` | Assert Series are equal                 |
| `df.equals(other)`                 | Check if DataFrames are equal           |
| `df.compare(other)`                | Compare DataFrames and show differences |

## Performance and Memory

| Method                       | Definition                           |
| ---------------------------- | ------------------------------------ |
| `df.copy()`                  | Create copy of DataFrame             |
| `df.memory_usage(deep=True)` | Memory usage including object dtypes |
| `pd.eval(expression)`        | Evaluate expression efficiently      |
| `df.eval(expression)`        | Evaluate expression on DataFrame     |

## Styling and Display

| Method                           | Definition                |
| -------------------------------- | ------------------------- |
| `df.style`                       | Access styler object      |
| `df.style.highlight_max()`       | Highlight maximum values  |
| `df.style.background_gradient()` | Apply background gradient |
| `df.style.format()`              | Format values for display |
| `pd.set_option(option, value)`   | Set pandas options        |

---

## Usage Examples

```python
import pandas as pd

# Create DataFrame
df = pd.DataFrame({
    'name': ['Alice', 'Bob', 'Charlie'],
    'age': [25, 30, 35],
    'salary': [50000, 60000, 70000]
})

# Basic operations
filtered = df[df.age > 25]
grouped = df.groupby('age').mean()
sorted_df = df.sort_values('salary')

# Data manipulation
df['bonus'] = df['salary'] * 0.1
df_filled = df.fillna(0)

# String operations
df['name_upper'] = df['name'].str.upper()

# Aggregation
summary = df.agg({
    'age': ['mean', 'std'],
    'salary': ['min', 'max']
})

# Export
df.to_csv('output.csv', index=False)
```

---

_This reference covers the most frequently used pandas methods. For complete documentation, visit [pandas.pydata.org](https://pandas.pydata.org/docs/)._
