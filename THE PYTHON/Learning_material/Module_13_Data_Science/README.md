# Module 13: Data Science with NumPy & Pandas

## 🎯 Learning Objectives

By the end of this module, you will:

-   Master NumPy for numerical computing
-   Use Pandas for data manipulation and analysis
-   Perform data cleaning and preprocessing
-   Create data visualizations with Matplotlib
-   Apply statistical analysis techniques
-   Work with real-world datasets

## 📖 Theory

### Introduction to Data Science

Data Science is an interdisciplinary field that uses scientific methods, algorithms, and systems to extract insights from structured and unstructured data. Python has become the go-to language for data science due to its powerful libraries and ease of use.

#### Key Python Libraries for Data Science:

- **NumPy**: Numerical computing with arrays
- **Pandas**: Data manipulation and analysis
- **Matplotlib/Seaborn**: Data visualization
- **Scikit-learn**: Machine learning
- **SciPy**: Scientific computing
- **Jupyter**: Interactive computing environment

## NumPy Fundamentals

NumPy (Numerical Python) is the foundation of the Python data science ecosystem, providing support for large multi-dimensional arrays and mathematical functions.

### NumPy Arrays

```python
import numpy as np

# Creating arrays
arr1 = np.array([1, 2, 3, 4, 5])  # 1D array
arr2 = np.array([[1, 2, 3], [4, 5, 6]])  # 2D array
arr3 = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])  # 3D array

print(f"1D array: {arr1}")
print(f"2D array:\n{arr2}")
print(f"3D array:\n{arr3}")

# Array properties
print(f"Shape of arr2: {arr2.shape}")
print(f"Data type: {arr2.dtype}")
print(f"Number of dimensions: {arr2.ndim}")
print(f"Size (total elements): {arr2.size}")

# Array creation functions
zeros = np.zeros((3, 4))  # Array of zeros
ones = np.ones((2, 3))    # Array of ones
full = np.full((2, 2), 7) # Array filled with specific value
identity = np.eye(3)      # Identity matrix
random_arr = np.random.random((2, 3))  # Random values

# Range arrays
range_arr = np.arange(0, 10, 2)    # [0, 2, 4, 6, 8]
linspace_arr = np.linspace(0, 1, 5)  # [0, 0.25, 0.5, 0.75, 1]
```

### Array Operations and Broadcasting

```python
import numpy as np

# Basic operations
arr = np.array([1, 2, 3, 4, 5])

# Element-wise operations
print(f"Original: {arr}")
print(f"Add 10: {arr + 10}")
print(f"Multiply by 2: {arr * 2}")
print(f"Square: {arr ** 2}")
print(f"Square root: {np.sqrt(arr)}")

# Array to array operations
arr1 = np.array([1, 2, 3])
arr2 = np.array([4, 5, 6])

print(f"Addition: {arr1 + arr2}")
print(f"Multiplication: {arr1 * arr2}")
print(f"Dot product: {np.dot(arr1, arr2)}")

# Broadcasting - operations between arrays of different shapes
matrix = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
vector = np.array([10, 20, 30])

print(f"Matrix:\n{matrix}")
print(f"Vector: {vector}")
print(f"Matrix + vector:\n{matrix + vector}")  # Broadcasting

# Universal functions (ufuncs)
angles = np.array([0, np.pi/2, np.pi])
print(f"Sine: {np.sin(angles)}")
print(f"Cosine: {np.cos(angles)}")
print(f"Exponential: {np.exp([1, 2, 3])}")
print(f"Logarithm: {np.log([1, np.e, np.e**2])}")
```

### Array Indexing and Slicing

```python
import numpy as np

# 1D array indexing
arr = np.array([10, 20, 30, 40, 50])
print(f"First element: {arr[0]}")
print(f"Last element: {arr[-1]}")
print(f"Slice [1:4]: {arr[1:4]}")
print(f"Every second element: {arr[::2]}")

# 2D array indexing
matrix = np.array([[1, 2, 3, 4],
                   [5, 6, 7, 8],
                   [9, 10, 11, 12]])

print(f"Element at [1, 2]: {matrix[1, 2]}")  # Row 1, Column 2
print(f"First row: {matrix[0, :]}")
print(f"Second column: {matrix[:, 1]}")
print(f"Submatrix:\n{matrix[0:2, 1:3]}")

# Boolean indexing
arr = np.array([1, 2, 3, 4, 5, 6])
mask = arr > 3
print(f"Mask (arr > 3): {mask}")
print(f"Elements > 3: {arr[mask]}")
print(f"Elements > 3 (direct): {arr[arr > 3]}")

# Fancy indexing
arr = np.array([10, 20, 30, 40, 50])
indices = [0, 2, 4]
print(f"Elements at indices {indices}: {arr[indices]}")

# 2D fancy indexing
matrix = np.arange(12).reshape(3, 4)
row_indices = [0, 2]
col_indices = [1, 3]
print(f"Selected elements: {matrix[row_indices, col_indices]}")
```

### Array Reshaping and Manipulation

```python
import numpy as np

# Reshaping arrays
arr = np.arange(12)
print(f"Original: {arr}")

reshaped = arr.reshape(3, 4)
print(f"Reshaped (3x4):\n{reshaped}")

# Flattening
flattened = reshaped.flatten()  # Returns copy
raveled = reshaped.ravel()     # Returns view if possible
print(f"Flattened: {flattened}")

# Transposing
print(f"Transposed:\n{reshaped.T}")

# Joining arrays
arr1 = np.array([[1, 2], [3, 4]])
arr2 = np.array([[5, 6], [7, 8]])

# Concatenation
concat_rows = np.concatenate([arr1, arr2], axis=0)  # Stack vertically
concat_cols = np.concatenate([arr1, arr2], axis=1)  # Stack horizontally

print(f"Concatenate rows:\n{concat_rows}")
print(f"Concatenate columns:\n{concat_cols}")

# Stack functions
vstack = np.vstack([arr1, arr2])  # Vertical stack
hstack = np.hstack([arr1, arr2])  # Horizontal stack

# Splitting arrays
arr = np.arange(16).reshape(4, 4)
print(f"Original array:\n{arr}")

# Split into equal parts
split_arrays = np.split(arr, 2, axis=0)  # Split rows
for i, sub_arr in enumerate(split_arrays):
    print(f"Split {i}:\n{sub_arr}")
```

### Statistical Operations

```python
import numpy as np

# Sample data
data = np.array([[1, 2, 3, 4],
                 [5, 6, 7, 8],
                 [9, 10, 11, 12]])

# Basic statistics
print(f"Data:\n{data}")
print(f"Mean: {np.mean(data)}")
print(f"Median: {np.median(data)}")
print(f"Standard deviation: {np.std(data)}")
print(f"Variance: {np.var(data)}")
print(f"Min: {np.min(data)}")
print(f"Max: {np.max(data)}")
print(f"Sum: {np.sum(data)}")

# Axis-specific operations
print(f"Mean along axis 0 (columns): {np.mean(data, axis=0)}")
print(f"Mean along axis 1 (rows): {np.mean(data, axis=1)}")
print(f"Sum along axis 0: {np.sum(data, axis=0)}")

# Other useful functions
print(f"Cumulative sum: {np.cumsum(data, axis=1)}")
print(f"Index of max element: {np.argmax(data)}")
print(f"Index of min element: {np.argmin(data)}")

# Percentiles and quantiles
print(f"25th percentile: {np.percentile(data, 25)}")
print(f"75th percentile: {np.percentile(data, 75)}")
print(f"Interquartile range: {np.percentile(data, 75) - np.percentile(data, 25)}")
```

## Pandas Fundamentals

Pandas provides high-performance data structures and analysis tools, built on top of NumPy.

### Series - One-Dimensional Data

```python
import pandas as pd
import numpy as np

# Creating Series
s1 = pd.Series([1, 2, 3, 4, 5])  # From list
s2 = pd.Series([1, 2, 3, 4, 5], index=['a', 'b', 'c', 'd', 'e'])  # Custom index
s3 = pd.Series({'A': 1, 'B': 2, 'C': 3})  # From dictionary
s4 = pd.Series(np.random.randn(5), index=['x', 'y', 'z', 'w', 'v'])  # From NumPy

print(f"Series with default index:\n{s1}")
print(f"Series with custom index:\n{s2}")
print(f"Series from dict:\n{s3}")

# Series properties
print(f"Values: {s2.values}")
print(f"Index: {s2.index}")
print(f"Data type: {s2.dtype}")
print(f"Shape: {s2.shape}")
print(f"Size: {s2.size}")

# Indexing and selection
print(f"Element 'b': {s2['b']}")
print(f"Elements 'a' and 'c': {s2[['a', 'c']]}")
print(f"Slice 'b':'d': {s2['b':'d']}")
print(f"Boolean indexing (>2): {s2[s2 > 2]}")

# Series operations
s = pd.Series([10, 20, 30, 40, 50])
print(f"Original: {s}")
print(f"Add 5: {s + 5}")
print(f"Multiply by 2: {s * 2}")
print(f"Apply function: {s.apply(lambda x: x**2)}")
```

### DataFrames - Two-Dimensional Data

```python
import pandas as pd
import numpy as np

# Creating DataFrames
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'Diana'],
    'Age': [25, 30, 35, 28],
    'City': ['New York', 'London', 'Tokyo', 'Paris'],
    'Salary': [50000, 60000, 70000, 55000]
}

df = pd.DataFrame(data)
print(f"DataFrame:\n{df}")

# DataFrame from nested lists
data_list = [
    ['Alice', 25, 'New York', 50000],
    ['Bob', 30, 'London', 60000],
    ['Charlie', 35, 'Tokyo', 70000],
    ['Diana', 28, 'Paris', 55000]
]
df2 = pd.DataFrame(data_list, columns=['Name', 'Age', 'City', 'Salary'])

# DataFrame properties
print(f"Shape: {df.shape}")
print(f"Columns: {df.columns}")
print(f"Index: {df.index}")
print(f"Data types:\n{df.dtypes}")
print(f"Info:\n{df.info()}")

# Basic statistics
print(f"Describe:\n{df.describe()}")
print(f"Mean age: {df['Age'].mean()}")
print(f"Max salary: {df['Salary'].max()}")

# Column selection
print(f"Name column:\n{df['Name']}")
print(f"Multiple columns:\n{df[['Name', 'Age']]}")

# Row selection
print(f"First row:\n{df.iloc[0]}")  # By position
print(f"Row by index:\n{df.loc[0]}")  # By label
print(f"Multiple rows:\n{df.iloc[0:2]}")
```

### Data Selection and Filtering

```python
import pandas as pd

# Sample data
df = pd.DataFrame({
    'Name': ['Alice', 'Bob', 'Charlie', 'Diana', 'Eve'],
    'Age': [25, 30, 35, 28, 32],
    'City': ['New York', 'London', 'Tokyo', 'Paris', 'Berlin'],
    'Salary': [50000, 60000, 70000, 55000, 65000],
    'Department': ['IT', 'HR', 'IT', 'Finance', 'IT']
})

print(f"Original DataFrame:\n{df}")

# Boolean indexing
high_salary = df[df['Salary'] > 55000]
print(f"High salary employees:\n{high_salary}")

# Multiple conditions
it_high_salary = df[(df['Department'] == 'IT') & (df['Salary'] > 55000)]
print(f"IT employees with high salary:\n{it_high_salary}")

# Using query method
query_result = df.query('Age > 30 and Salary < 70000')
print(f"Query result:\n{query_result}")

# isin method for multiple values
cities_of_interest = df[df['City'].isin(['Tokyo', 'Paris'])]
print(f"Employees in Tokyo or Paris:\n{cities_of_interest}")

# String operations
name_with_a = df[df['Name'].str.contains('a', case=False)]
print(f"Names containing 'a':\n{name_with_a}")

# Setting values
df_copy = df.copy()
df_copy.loc[df_copy['Age'] > 30, 'Senior'] = True
df_copy.loc[df_copy['Age'] <= 30, 'Senior'] = False
print(f"DataFrame with Senior column:\n{df_copy}")
```

### Data Manipulation and Cleaning

```python
import pandas as pd
import numpy as np

# Sample data with missing values and duplicates
df = pd.DataFrame({
    'Name': ['Alice', 'Bob', 'Charlie', 'Diana', 'Alice', 'Frank', 'Grace'],
    'Age': [25, np.nan, 35, 28, 25, 40, np.nan],
    'City': ['New York', 'London', np.nan, 'Paris', 'New York', 'Berlin', 'Madrid'],
    'Salary': [50000, 60000, 70000, np.nan, 50000, 80000, 45000]
})

print(f"Original DataFrame:\n{df}")

# Handling missing values
print(f"Missing values per column:\n{df.isnull().sum()}")
print(f"Any missing values: {df.isnull().any().any()}")

# Fill missing values
df_filled = df.copy()
df_filled['Age'].fillna(df_filled['Age'].mean(), inplace=True)  # Fill with mean
df_filled['City'].fillna('Unknown', inplace=True)  # Fill with constant
df_filled['Salary'].fillna(method='ffill', inplace=True)  # Forward fill

print(f"After filling missing values:\n{df_filled}")

# Drop missing values
df_dropped = df.dropna()  # Drop rows with any NaN
print(f"After dropping NaN rows:\n{df_dropped}")

df_dropped_cols = df.dropna(axis=1)  # Drop columns with any NaN
print(f"After dropping NaN columns:\n{df_dropped_cols}")

# Handling duplicates
print(f"Duplicate rows: {df.duplicated().sum()}")
df_no_duplicates = df.drop_duplicates()
print(f"After removing duplicates:\n{df_no_duplicates}")

# Data type conversion
df_types = df.copy()
df_types['Age'] = df_types['Age'].astype('Int64')  # Nullable integer
print(f"Data types after conversion:\n{df_types.dtypes}")

# Renaming columns
df_renamed = df.rename(columns={'Name': 'Employee_Name', 'Age': 'Employee_Age'})
print(f"Renamed columns: {df_renamed.columns.tolist()}")

# Adding new columns
df_new = df.copy()
df_new['Age_Group'] = df_new['Age'].apply(lambda x: 'Young' if pd.notna(x) and x < 30 else 'Senior' if pd.notna(x) else 'Unknown')
print(f"With new column:\n{df_new[['Name', 'Age', 'Age_Group']]}")
```

### Grouping and Aggregation

```python
import pandas as pd
import numpy as np

# Sample sales data
sales_data = pd.DataFrame({
    'Date': pd.date_range('2023-01-01', periods=100),
    'Product': np.random.choice(['A', 'B', 'C'], 100),
    'Category': np.random.choice(['Electronics', 'Clothing', 'Books'], 100),
    'Sales': np.random.randint(100, 1000, 100),
    'Quantity': np.random.randint(1, 20, 100),
    'Region': np.random.choice(['North', 'South', 'East', 'West'], 100)
})

print(f"Sales data shape: {sales_data.shape}")
print(f"First few rows:\n{sales_data.head()}")

# Basic grouping
product_sales = sales_data.groupby('Product')['Sales'].sum()
print(f"Sales by Product:\n{product_sales}")

# Multiple aggregations
product_stats = sales_data.groupby('Product').agg({
    'Sales': ['sum', 'mean', 'count'],
    'Quantity': ['sum', 'mean']
})
print(f"Product statistics:\n{product_stats}")

# Custom aggregation functions
def sales_range(x):
    return x.max() - x.min()

custom_agg = sales_data.groupby('Category').agg({
    'Sales': ['sum', 'mean', sales_range]
})
print(f"Custom aggregation:\n{custom_agg}")

# Multiple groupby columns
region_category = sales_data.groupby(['Region', 'Category'])['Sales'].sum()
print(f"Sales by Region and Category:\n{region_category}")

# Transform and apply
sales_data['Sales_Pct_of_Product'] = sales_data.groupby('Product')['Sales'].transform(lambda x: x / x.sum() * 100)
print(f"Sales percentage by product:\n{sales_data[['Product', 'Sales', 'Sales_Pct_of_Product']].head(10)}")

# Pivot tables
pivot_table = sales_data.pivot_table(
    values='Sales', 
    index='Product', 
    columns='Region', 
    aggfunc='sum',
    fill_value=0
)
print(f"Pivot table:\n{pivot_table}")
```

### Time Series Analysis

```python
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Create time series data
dates = pd.date_range('2023-01-01', '2023-12-31', freq='D')
values = np.random.randn(len(dates)).cumsum() + 100

ts = pd.Series(values, index=dates)
print(f"Time series shape: {ts.shape}")
print(f"First 10 values:\n{ts.head(10)}")

# Time-based indexing
print(f"January 2023:\n{ts['2023-01'].head()}")
print(f"Specific date: {ts['2023-06-15']}")
print(f"Date range: {ts['2023-06-01':'2023-06-10']}")

# Resampling
monthly_mean = ts.resample('M').mean()
print(f"Monthly averages:\n{monthly_mean}")

weekly_sum = ts.resample('W').sum()
print(f"Weekly sums (first 10):\n{weekly_sum.head(10)}")

# Rolling operations
ts_rolling = ts.rolling(window=7).mean()  # 7-day moving average
print(f"7-day moving average (last 10):\n{ts_rolling.tail(10)}")

# Time shifts
ts_shifted = ts.shift(1)  # Shift by 1 day
ts_diff = ts - ts_shifted  # Daily change
print(f"Daily changes (first 10):\n{ts_diff.dropna().head(10)}")

# Date/time components
df_ts = pd.DataFrame({
    'value': ts,
    'year': ts.index.year,
    'month': ts.index.month,
    'day_of_week': ts.index.dayofweek,
    'quarter': ts.index.quarter
})
print(f"Time components:\n{df_ts.head()}")

# Seasonal analysis
quarterly_stats = df_ts.groupby('quarter')['value'].agg(['mean', 'std'])
print(f"Quarterly statistics:\n{quarterly_stats}")
```

## Data Visualization with Matplotlib

```python
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# Set style
plt.style.use('seaborn-v0_8')

# Sample data
np.random.seed(42)
data = pd.DataFrame({
    'x': np.random.randn(100),
    'y': np.random.randn(100),
    'category': np.random.choice(['A', 'B', 'C'], 100)
})

# Basic plots
fig, axes = plt.subplots(2, 2, figsize=(12, 10))

# Line plot
x = np.linspace(0, 10, 100)
y = np.sin(x)
axes[0, 0].plot(x, y, label='sin(x)')
axes[0, 0].plot(x, np.cos(x), label='cos(x)')
axes[0, 0].set_title('Line Plot')
axes[0, 0].set_xlabel('X')
axes[0, 0].set_ylabel('Y')
axes[0, 0].legend()
axes[0, 0].grid(True)

# Scatter plot
for category in data['category'].unique():
    subset = data[data['category'] == category]
    axes[0, 1].scatter(subset['x'], subset['y'], label=f'Category {category}', alpha=0.7)
axes[0, 1].set_title('Scatter Plot')
axes[0, 1].set_xlabel('X')
axes[0, 1].set_ylabel('Y')
axes[0, 1].legend()

# Histogram
axes[1, 0].hist(data['x'], bins=20, alpha=0.7, color='skyblue', edgecolor='black')
axes[1, 0].set_title('Histogram')
axes[1, 0].set_xlabel('Value')
axes[1, 0].set_ylabel('Frequency')

# Bar plot
category_counts = data['category'].value_counts()
axes[1, 1].bar(category_counts.index, category_counts.values, color=['red', 'green', 'blue'])
axes[1, 1].set_title('Bar Plot')
axes[1, 1].set_xlabel('Category')
axes[1, 1].set_ylabel('Count')

plt.tight_layout()
plt.show()

# Box plot example
fig, ax = plt.subplots(figsize=(8, 6))
data.boxplot(column='x', by='category', ax=ax)
plt.title('Box Plot by Category')
plt.suptitle('')  # Remove automatic title
plt.show()

# Pandas plotting integration
sales_data = pd.DataFrame({
    'Month': pd.date_range('2023-01', periods=12, freq='M'),
    'Sales': [100, 120, 140, 110, 160, 180, 200, 190, 220, 240, 210, 250]
})

# Multiple plot types with pandas
fig, axes = plt.subplots(1, 3, figsize=(15, 5))

sales_data.plot(x='Month', y='Sales', kind='line', ax=axes[0], title='Sales Trend')
sales_data.plot(x='Month', y='Sales', kind='bar', ax=axes[1], title='Monthly Sales')
sales_data['Sales'].hist(bins=10, ax=axes[2], title='Sales Distribution')

plt.tight_layout()
plt.show()
```

## 💻 Hands-On Examples

### Example 1: Complete Data Analysis Workflow

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime

# Simulate e-commerce data
np.random.seed(42)
n_records = 1000

# Generate synthetic data
customers = [f'Customer_{i:04d}' for i in range(1, 201)]
products = ['Product_A', 'Product_B', 'Product_C', 'Product_D', 'Product_E']
categories = ['Electronics', 'Clothing', 'Books', 'Home', 'Sports']

data = {
    'order_id': range(1, n_records + 1),
    'customer_id': np.random.choice(customers, n_records),
    'product': np.random.choice(products, n_records),
    'category': np.random.choice(categories, n_records),
    'quantity': np.random.randint(1, 10, n_records),
    'unit_price': np.random.uniform(10, 200, n_records),
    'order_date': pd.date_range('2023-01-01', periods=n_records, freq='8H') + pd.to_timedelta(np.random.randint(-4, 4, n_records), unit='H')
}

df = pd.DataFrame(data)
df['total_amount'] = df['quantity'] * df['unit_price']
df['order_date'] = df['order_date'].dt.date

print("Dataset Overview:")
print(f"Shape: {df.shape}")
print(f"Columns: {df.columns.tolist()}")
print(f"\nFirst 5 rows:\n{df.head()}")
print(f"\nData types:\n{df.dtypes}")
print(f"\nBasic statistics:\n{df.describe()}")

# Data quality check
print("\nData Quality Check:")
print(f"Missing values:\n{df.isnull().sum()}")
print(f"Duplicate rows: {df.duplicated().sum()}")

# Analysis 1: Sales by Product
print("\n1. Sales Analysis by Product:")
product_sales = df.groupby('product').agg({
    'total_amount': ['sum', 'mean', 'count'],
    'quantity': 'sum'
}).round(2)
print(product_sales)

# Analysis 2: Customer behavior
print("\n2. Customer Analysis:")
customer_stats = df.groupby('customer_id').agg({
    'total_amount': ['sum', 'count', 'mean'],
    'quantity': 'sum'
}).round(2)

# Top 10 customers by total spend
top_customers = customer_stats.sort_values(('total_amount', 'sum'), ascending=False).head(10)
print("Top 10 customers by total spend:")
print(top_customers)

# Analysis 3: Time series analysis
print("\n3. Time Series Analysis:")
df['order_date'] = pd.to_datetime(df['order_date'])
df['year_month'] = df['order_date'].dt.to_period('M')

monthly_sales = df.groupby('year_month').agg({
    'total_amount': 'sum',
    'order_id': 'count'
}).rename(columns={'order_id': 'order_count'})

print("Monthly sales summary:")
print(monthly_sales)

# Visualization
fig, axes = plt.subplots(2, 2, figsize=(15, 12))

# 1. Product sales bar chart
product_sales_simple = df.groupby('product')['total_amount'].sum().sort_values(ascending=False)
axes[0, 0].bar(product_sales_simple.index, product_sales_simple.values)
axes[0, 0].set_title('Total Sales by Product')
axes[0, 0].set_ylabel('Sales Amount')
axes[0, 0].tick_params(axis='x', rotation=45)

# 2. Category distribution pie chart
category_sales = df.groupby('category')['total_amount'].sum()
axes[0, 1].pie(category_sales.values, labels=category_sales.index, autopct='%1.1f%%')
axes[0, 1].set_title('Sales Distribution by Category')

# 3. Monthly sales trend
monthly_sales.reset_index(inplace=True)
monthly_sales['year_month_str'] = monthly_sales['year_month'].astype(str)
axes[1, 0].plot(range(len(monthly_sales)), monthly_sales['total_amount'], marker='o')
axes[1, 0].set_title('Monthly Sales Trend')
axes[1, 0].set_xlabel('Month')
axes[1, 0].set_ylabel('Sales Amount')
axes[1, 0].set_xticks(range(len(monthly_sales)))
axes[1, 0].set_xticklabels(monthly_sales['year_month_str'], rotation=45)

# 4. Price distribution histogram
axes[1, 1].hist(df['unit_price'], bins=30, alpha=0.7, edgecolor='black')
axes[1, 1].set_title('Unit Price Distribution')
axes[1, 1].set_xlabel('Unit Price')
axes[1, 1].set_ylabel('Frequency')

plt.tight_layout()
plt.show()

# Advanced analysis: Customer segmentation
print("\n4. Customer Segmentation:")
customer_summary = df.groupby('customer_id').agg({
    'total_amount': ['sum', 'mean', 'count'],
    'order_date': ['min', 'max']
}).round(2)

# Flatten column names
customer_summary.columns = ['_'.join(col).strip() for col in customer_summary.columns]
customer_summary['days_between_orders'] = (customer_summary['order_date_max'] - customer_summary['order_date_min']).dt.days

# Categorize customers
def categorize_customer(row):
    total_spend = row['total_amount_sum']
    order_count = row['total_amount_count']
    avg_spend = row['total_amount_mean']
    
    if total_spend > customer_summary['total_amount_sum'].quantile(0.8):
        return 'High Value'
    elif order_count > customer_summary['total_amount_count'].quantile(0.7):
        return 'Frequent Buyer'
    elif avg_spend > customer_summary['total_amount_mean'].quantile(0.6):
        return 'Big Spender'
    else:
        return 'Regular'

customer_summary['segment'] = customer_summary.apply(categorize_customer, axis=1)
print("Customer segmentation:")
print(customer_summary['segment'].value_counts())

print("\nSegment characteristics:")
segment_stats = customer_summary.groupby('segment').agg({
    'total_amount_sum': ['mean', 'median'],
    'total_amount_count': ['mean', 'median'],
    'total_amount_mean': ['mean', 'median']
}).round(2)
print(segment_stats)
```

### Example 2: Statistical Analysis and Correlation

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

# Generate sample dataset
np.random.seed(42)
n = 500

# Create correlated variables
data = {
    'age': np.random.randint(18, 70, n),
    'income': np.random.normal(50000, 15000, n),
    'education_years': np.random.randint(10, 20, n),
    'hours_worked': np.random.normal(40, 8, n)
}

# Add some correlations
data['income'] += data['age'] * 500 + data['education_years'] * 2000 + np.random.normal(0, 5000, n)
data['hours_worked'] += data['income'] / 2000 + np.random.normal(0, 3, n)

# Add categorical variable
data['job_category'] = np.random.choice(['Tech', 'Finance', 'Healthcare', 'Education', 'Other'], n)

# Create DataFrame
df = pd.DataFrame(data)

# Ensure positive values where appropriate
df['income'] = np.abs(df['income'])
df['hours_worked'] = np.clip(df['hours_worked'], 10, 80)

print("Dataset Overview:")
print(df.describe())
print(f"\nData types:\n{df.dtypes}")

# Correlation analysis
print("\nCorrelation Analysis:")
correlation_matrix = df.select_dtypes(include=[np.number]).corr()
print(correlation_matrix)

# Statistical tests
print("\nStatistical Tests:")

# 1. Correlation test between income and age
age_income_corr, age_income_p = stats.pearsonr(df['age'], df['income'])
print(f"Age-Income correlation: {age_income_corr:.3f} (p-value: {age_income_p:.3f})")

# 2. T-test between tech vs non-tech salaries
tech_income = df[df['job_category'] == 'Tech']['income']
non_tech_income = df[df['job_category'] != 'Tech']['income']
t_stat, t_p = stats.ttest_ind(tech_income, non_tech_income)
print(f"Tech vs Non-tech income t-test: t={t_stat:.3f}, p={t_p:.3f}")

# 3. ANOVA test for income across job categories
job_groups = [df[df['job_category'] == cat]['income'] for cat in df['job_category'].unique()]
f_stat, f_p = stats.f_oneway(*job_groups)
print(f"ANOVA for income across job categories: F={f_stat:.3f}, p={f_p:.3f}")

# Visualization
fig, axes = plt.subplots(2, 3, figsize=(18, 12))

# 1. Correlation heatmap
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', center=0, ax=axes[0, 0])
axes[0, 0].set_title('Correlation Matrix')

# 2. Scatter plot with regression line
axes[0, 1].scatter(df['age'], df['income'], alpha=0.6)
z = np.polyfit(df['age'], df['income'], 1)
p = np.poly1d(z)
axes[0, 1].plot(df['age'], p(df['age']), "r--", alpha=0.8)
axes[0, 1].set_xlabel('Age')
axes[0, 1].set_ylabel('Income')
axes[0, 1].set_title(f'Age vs Income (r={age_income_corr:.3f})')

# 3. Box plot for income by job category
df.boxplot(column='income', by='job_category', ax=axes[0, 2])
axes[0, 2].set_title('Income Distribution by Job Category')
axes[0, 2].set_xlabel('Job Category')
axes[0, 2].tick_params(axis='x', rotation=45)

# 4. Distribution plots
axes[1, 0].hist(df['income'], bins=30, alpha=0.7, edgecolor='black')
axes[1, 0].set_title('Income Distribution')
axes[1, 0].set_xlabel('Income')
axes[1, 0].set_ylabel('Frequency')

# 5. Scatter matrix (subset)
scatter_vars = ['age', 'income', 'education_years', 'hours_worked']
pd.plotting.scatter_matrix(df[scatter_vars], ax=axes[1, 1], alpha=0.6, figsize=(8, 8))
axes[1, 1].set_title('Scatter Matrix')

# 6. Q-Q plot for normality test
stats.probplot(df['income'], dist="norm", plot=axes[1, 2])
axes[1, 2].set_title('Q-Q Plot: Income vs Normal Distribution')

plt.tight_layout()
plt.show()

# Advanced statistical analysis
print("\nAdvanced Analysis:")

# 1. Multiple regression analysis
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

# Prepare features
X = df[['age', 'education_years', 'hours_worked']]
y = df['income']

# Fit model
model = LinearRegression()
model.fit(X, y)
y_pred = model.predict(X)
r2 = r2_score(y, y_pred)

print(f"\nMultiple Regression Results:")
print(f"R-squared: {r2:.3f}")
print(f"Coefficients:")
for feature, coef in zip(X.columns, model.coef_):
    print(f"  {feature}: {coef:.2f}")
print(f"Intercept: {model.intercept_:.2f}")

# 2. Distribution analysis
print(f"\nDistribution Analysis:")
for column in df.select_dtypes(include=[np.number]).columns:
    shapiro_stat, shapiro_p = stats.shapiro(df[column].sample(min(len(df), 5000)))  # Shapiro-Wilk test
    print(f"{column}: Shapiro-Wilk p-value = {shapiro_p:.4f} ({'Normal' if shapiro_p > 0.05 else 'Non-normal'})")

# 3. Outlier detection using IQR
print(f"\nOutlier Detection (IQR method):")
for column in df.select_dtypes(include=[np.number]).columns:
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)
    IQR = Q3 - Q1
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
    outliers = df[(df[column] < lower_bound) | (df[column] > upper_bound)]
    print(f"{column}: {len(outliers)} outliers ({len(outliers)/len(df)*100:.1f}%)")
```

## 🏋️ Practice Exercises

### Exercise 1: NumPy Array Manipulation
Create a program that:
- Generates a 3D array representing sales data (time, product, region)
- Performs various slicing and aggregation operations
- Calculates statistical measures across different dimensions

### Exercise 2: Pandas Data Cleaning Pipeline
Build a data cleaning pipeline for a messy dataset:
- Handle missing values with different strategies
- Detect and remove duplicates
- Convert data types appropriately
- Create validation rules

### Exercise 3: Time Series Analysis
Analyze stock price data:
- Load historical stock data
- Calculate moving averages and volatility
- Identify trends and seasonality
- Create forecasting models

### Exercise 4: Statistical Analysis Project
Perform comprehensive statistical analysis:
- Hypothesis testing
- Correlation analysis
- Regression modeling
- Visualization of results

## 🎯 Mini Projects

### Project 1: Sales Dashboard
Create an interactive sales analysis dashboard:
- Data loading and preprocessing
- Multiple visualization types
- Key performance indicators
- Trend analysis and forecasting

### Project 2: Customer Analytics
Build a customer analytics system:
- Customer segmentation
- Lifetime value calculation
- Churn prediction
- Recommendation engine basics

### Project 3: Financial Data Analysis
Develop a financial analysis tool:
- Portfolio performance analysis
- Risk metrics calculation
- Correlation analysis between assets
- Backtesting trading strategies

## 🔍 Common Data Science Pitfalls

1. **Data Quality Issues**: Always validate and clean your data
2. **Survivorship Bias**: Be aware of missing or excluded data
3. **Correlation vs Causation**: Don't assume correlation implies causation
4. **Overfitting**: Ensure models generalize well to new data
5. **Scale Sensitivity**: Normalize features when necessary

## 📚 Additional Resources

- "Python for Data Analysis" by Wes McKinney
- "NumPy documentation and tutorials"
- "Pandas documentation and cookbook"
- "Matplotlib and Seaborn galleries"
- Jupyter Notebook tutorials

---

_This module provides the foundation for data science in Python, covering the essential tools and techniques for data manipulation, analysis, and visualization._
