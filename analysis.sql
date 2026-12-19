WITH monthly AS (
    SELECT substr(order_date, 1, 7) AS month,
           COUNT(DISTINCT order_id) AS orders,
           ROUND(SUM(quantity * unit_price), 2) AS revenue,
           ROUND(SUM(quantity * (unit_price - unit_cost)), 2) AS gross_profit
    FROM sales
    GROUP BY substr(order_date, 1, 7)
), trends AS (
    SELECT month, orders, revenue, gross_profit,
           LAG(revenue) OVER (ORDER BY month) AS prior_month_revenue
    FROM monthly
)
SELECT month, orders, revenue, gross_profit,
       CASE WHEN prior_month_revenue IS NULL OR prior_month_revenue = 0 THEN NULL
            ELSE ROUND(100.0 * (revenue - prior_month_revenue) / prior_month_revenue, 2)
       END AS revenue_change_pct
FROM trends
ORDER BY month;

-- Product ranking with a window function.
WITH product_sales AS (
    SELECT product, ROUND(SUM(quantity * unit_price), 2) AS revenue
    FROM sales
    GROUP BY product
)
SELECT product, revenue, RANK() OVER (ORDER BY revenue DESC) AS revenue_rank
FROM product_sales
ORDER BY revenue_rank, product;
