-- Reference logic. Assumes normalized order_line, customer, product, shipment_event.
-- Shipment events must be aggregated BEFORE joining to the order-line fact.
WITH shipped AS (
    SELECT order_id, line_id, SUM(shipped_qty) AS shipped_qty
    FROM shipment_event
    GROUP BY order_id, line_id
)
SELECT o.order_id, o.line_id, c.market, c.customer_name,
       p.product_id, p.category, o.ordered_qty,
       COALESCE(s.shipped_qty, 0) AS shipped_qty,
       o.ordered_qty - COALESCE(s.shipped_qty, 0) AS open_qty,
       o.ordered_qty * o.unit_price_cents AS order_value_cents
FROM order_line o
LEFT JOIN customer c ON c.customer_id = o.customer_id
LEFT JOIN product p ON p.product_id = o.product_id
LEFT JOIN shipped s ON s.order_id = o.order_id AND s.line_id = o.line_id
