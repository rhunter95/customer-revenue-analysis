import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv('data/sales_data.csv')

# Total Revenue
print("\nTOTAL REVENUE")
print(df['revenue'].sum())

# Revenue by Region
print("\nREVENUE BY REGION")
print(df.groupby('region')['revenue'].sum())

# Top Customers
print("\nTOP CUSTOMERS")
print(
    df.groupby('customer_id')['revenue']
    .sum()
    .sort_values(ascending=False)
)

# Revenue by Product
print("\nREVENUE BY PRODUCT")
print(df.groupby('product')['revenue'].sum())

# Revenue by Region Chart
region_revenue = df.groupby('region')['revenue'].sum()

plt.figure(figsize=(6,4))
region_revenue.plot(kind='bar')

plt.title('Revenue by Region')
plt.xlabel('Region')
plt.ylabel('Revenue')

plt.tight_layout()
plt.savefig('images/revenue_by_region.png')

# Revenue by Product Chart
product_revenue = df.groupby('product')['revenue'].sum()

plt.figure(figsize=(6,4))
product_revenue.plot(kind='bar')

plt.title('Revenue by Product')
plt.xlabel('Product')
plt.ylabel('Revenue')

plt.tight_layout()
plt.savefig('images/revenue_by_product.png')

print("\nCharts saved to images folder.")
