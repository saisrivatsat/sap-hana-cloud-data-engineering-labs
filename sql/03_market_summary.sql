-- Amounts are USD cents and quantities share a common unit (each).
-- Calculate percentage from sums, not an unweighted average of line percentages.
SELECT market, COUNT(*) AS line_count,
       SUM(ordered_qty) AS ordered_qty,
       SUM(shipped_qty) AS shipped_qty,
       SUM(open_qty) AS open_qty,
       SUM(order_value_cents) AS value_cents,
       100.0 * SUM(shipped_qty) / NULLIF(SUM(ordered_qty), 0) AS fulfillment_pct
FROM fulfillment
GROUP BY market
ORDER BY market
