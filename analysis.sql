-- Total Revenue
SELECT SUM(revenue) AS total_revenue
FROM sales_data;

-- Revenue By Region
SELECT
    region,
    SUM(revenue) AS total_revenue
FROM sales_data
GROUP BY region
ORDER BY total_revenue DESC;

-- Top Customers
SELECT
    customer_id,
    SUM(revenue) AS customer_total
FROM sales_data
GROUP BY customer_id
ORDER BY customer_total DESC;

-- Revenue By Product
SELECT
    product,
    SUM(revenue) AS total_revenue
FROM sales_data
GROUP BY product
ORDER BY total_revenue DESC;
