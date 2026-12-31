-- Aggregate at market/product grain, then rank within each market.
-- DENSE_RANK preserves ties and may return more than N rows.
-- The constant 2 is a portable local example; bind a validated integer parameter
-- in the HANA calculation-view implementation.
WITH totals AS (
    SELECT market, product_id, SUM(order_value_cents) AS value_cents
    FROM fulfillment
    GROUP BY market, product_id
),
ranked AS (
    SELECT market, product_id, value_cents,
           DENSE_RANK() OVER (PARTITION BY market ORDER BY value_cents DESC) AS product_rank
    FROM totals
)
SELECT market, product_id, value_cents, product_rank
FROM ranked
WHERE product_rank <= 2
ORDER BY market, product_rank, product_id
