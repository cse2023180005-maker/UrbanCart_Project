-- Query 1
-- Total revenue, order count, and average order value by category (net of discounts)

SELECT
    p.category,

    ROUND(
        SUM(
            oi.quantity *
            oi.unit_price *
            (1 - oi.discount)
        ),2
    ) AS total_revenue,

    COUNT(DISTINCT o.order_id)
        AS total_orders,

    ROUND(
        AVG(
            oi.quantity *
            oi.unit_price *
            (1 - oi.discount)
        ),2
    ) AS average_order_value

FROM products p

JOIN order_items oi
ON p.product_id = oi.product_id

JOIN orders o
ON oi.order_id = o.order_id

WHERE oi.quantity > 0

GROUP BY p.category

ORDER BY total_revenue DESC;


-- Query 2
-- Find the top 20 customers by lifetime spending, including their city and signup date.

SELECT
    c.customer_id,
    c.name,
    c.city,
    c.signup_date,

    ROUND(
        SUM(
            oi.quantity *
            oi.unit_price *
            (1 - oi.discount)
        ),
        2
    ) AS lifetime_spend,

    COUNT(DISTINCT o.order_id) AS total_orders

FROM customers c

JOIN orders o
    ON c.customer_id = o.customer_id

JOIN order_items oi
    ON o.order_id = oi.order_id

GROUP BY
    c.customer_id,
    c.name,
    c.city,
    c.signup_date

ORDER BY lifetime_spend DESC

LIMIT 20;


-- Query 3
-- Calculate the month-over-month revenue trend for the last 24 months using the LAG() window function.

WITH monthly_revenue AS (

    SELECT
        strftime('%Y-%m', o.order_date) AS order_month,

        ROUND(
            SUM(
                oi.quantity *
                oi.unit_price *
                (1 - oi.discount)
            ),
            2
        ) AS revenue

    FROM orders o

    JOIN order_items oi
        ON o.order_id = oi.order_id

    GROUP BY
        strftime('%Y-%m', o.order_date)

)

SELECT

    order_month,

    revenue,

    LAG(revenue)
        OVER (ORDER BY order_month)
        AS previous_month_revenue,

    ROUND(
        revenue -
        LAG(revenue)
            OVER (ORDER BY order_month),
        2
    ) AS revenue_difference

FROM monthly_revenue

ORDER BY order_month DESC

LIMIT 24;


-- Query 4 
-- Calculate the return rate for each product category using a Common Table Expression (CTE).

WITH category_returns AS (

    SELECT

        p.category,

        COUNT(*) AS total_items,

        SUM(
            CASE
                WHEN oi.quantity < 0 THEN 1
                ELSE 0
            END
        ) AS returned_items

    FROM products p

    JOIN order_items oi
        ON p.product_id = oi.product_id

    GROUP BY p.category

)

SELECT

    category,

    total_items,

    returned_items,

    ROUND(
        (CAST(returned_items AS REAL) / total_items) * 100,
        2
    ) AS return_rate_percent

FROM category_returns

ORDER BY return_rate_percent DESC;


-- Query 5: Identify customers who placed orders in every one of the last three calendar quarters.

WITH quarterly_orders AS (

    SELECT DISTINCT

        customer_id,

        strftime('%Y', order_date) ||
        '-Q' ||
        ((CAST(strftime('%m', order_date) AS INTEGER)-1)/3 +1)
        AS quarter

    FROM orders

),

last_three_quarters AS (

    SELECT DISTINCT quarter

    FROM quarterly_orders

    ORDER BY quarter DESC

    LIMIT 3

)

SELECT

    qo.customer_id,

    c.name,

    c.city,

    COUNT(DISTINCT qo.quarter) AS quarters_ordered

FROM quarterly_orders qo

JOIN customers c

    ON qo.customer_id = c.customer_id

WHERE qo.quarter IN (

    SELECT quarter

    FROM last_three_quarters

)

GROUP BY

    qo.customer_id,

    c.name,

    c.city

HAVING COUNT(DISTINCT qo.quarter) = 3

ORDER BY c.name;


-- Query 6: Retrieve the top 10 highest-rated products with at least 15 reviews.

SELECT

    p.product_id,

    p.name,

    p.category,

    ROUND(
        AVG(r.rating),
        2
    ) AS average_rating,

    COUNT(r.review_id) AS total_reviews

FROM products p

JOIN reviews r

    ON p.product_id = r.product_id

GROUP BY

    p.product_id,
    p.name,
    p.category

HAVING COUNT(r.review_id) >= 15

ORDER BY

    average_rating DESC,
    total_reviews DESC

LIMIT 10;


-- Query 7: Compute average session duration and pages viewed by device type for customers with at least one purchase.

SELECT

    ws.device,

    ROUND(
        AVG(ws.duration_minutes),
        2
    ) AS average_session_duration,

    ROUND(
        AVG(ws.pages_viewed),
        2
    ) AS average_pages_viewed

FROM web_sessions ws

WHERE EXISTS (

    SELECT 1

    FROM orders o

    WHERE o.customer_id = ws.customer_id

)

GROUP BY ws.device

ORDER BY average_session_duration DESC;


-- Query 8: Rank products by revenue within each category using the RANK() window function.

SELECT

    p.category,

    p.product_id,

    p.name,

    ROUND(

        SUM(
            oi.quantity *
            oi.unit_price *
            (1 - oi.discount)
        ),

        2

    ) AS total_revenue,

    RANK() OVER (

        PARTITION BY p.category

        ORDER BY

            SUM(
                oi.quantity *
                oi.unit_price *
                (1 - oi.discount)
            ) DESC

    ) AS revenue_rank

FROM products p

JOIN order_items oi

    ON p.product_id = oi.product_id

GROUP BY

    p.category,

    p.product_id,

    p.name

ORDER BY

    p.category,

    revenue_rank;


-- Query 9: Show the payment-method mix (share of orders) split by country.

SELECT

    c.country,

    o.payment_method,

    COUNT(*) AS total_orders,

    ROUND(

        COUNT(*) * 100.0 /

        SUM(COUNT(*))

        OVER(PARTITION BY c.country),

        2

    ) AS percentage

FROM customers c

JOIN orders o

    ON c.customer_id = o.customer_id

GROUP BY

    c.country,

    o.payment_method

ORDER BY

    c.country,

    percentage DESC;


-- Query 10: Identify the top customers by revenue from discounted purchases.

SELECT

    c.customer_id,

    c.name,

    c.country,

    ROUND(

        SUM(

            oi.quantity *
            oi.unit_price *
            (1 - oi.discount)

        ),

        2

    ) AS discounted_purchase_revenue,

    COUNT(DISTINCT o.order_id) AS total_orders

FROM customers c

JOIN orders o

    ON c.customer_id = o.customer_id

JOIN order_items oi

    ON o.order_id = oi.order_id

WHERE oi.discount > 0

GROUP BY

    c.customer_id,

    c.name,

    c.country

ORDER BY

    discounted_purchase_revenue DESC

LIMIT 10;