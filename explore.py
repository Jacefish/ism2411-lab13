import pandas as pd

# Exercise 1: Load the retail sales data
df = pd.read_csv('data/retail_sales.csv')

print("EXERCISE 1")
print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

# Exercise 2: Filter by region
south = df[df['region'] == 'South']

print("\nEXERCISE 2")
print(len(south))
print(south.head())
# Exercise 3: Top 5 by revenue
top5 = df.sort_values('revenue', ascending=False).head(5)

print("\nEXERCISE 3")
print(top5)
# Exercise 4: Two-condition filter
big_south = df[(df['region'] == 'South') & (df['revenue'] > 1000)]

print("\nEXERCISE 4")
print(len(big_south))
print(big_south.head())
# Exercise 5: A new column
df['per_unit'] = df['revenue'] / df['quantity']

print("\nEXERCISE 5")
print(df.head())
print(df['per_unit'].mean())
# Exercise 6: Unique values
print("\nEXERCISE 6")
print(df['region'].unique())
print(df['region'].nunique())
# Exercise 7: Select specific columns
selected = df[['region', 'product', 'revenue']]

print("\nEXERCISE 7")
print(selected.head())
# Exercise 8: Save explored data
df.to_csv('data/explored.csv', index=False)

print("\nEXERCISE 8")
print("Dataset saved successfully!")