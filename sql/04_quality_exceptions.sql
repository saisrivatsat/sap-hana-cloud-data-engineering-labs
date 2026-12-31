-- Any rows returned should be investigated, not silently dropped.
SELECT order_id, line_id, 'UNKNOWN_CUSTOMER' AS issue
FROM order_line o
WHERE NOT EXISTS (SELECT 1 FROM customer c WHERE c.customer_id = o.customer_id)
UNION ALL
SELECT order_id, line_id, 'UNKNOWN_PRODUCT'
FROM order_line o
WHERE NOT EXISTS (SELECT 1 FROM product p WHERE p.product_id = o.product_id)
UNION ALL
SELECT order_id, line_id, 'OVER_SHIPPED'
FROM fulfillment
WHERE shipped_qty > ordered_qty
UNION ALL
SELECT order_id, line_id, 'ORPHAN_SHIPMENT'
FROM shipment_event s
WHERE NOT EXISTS (
    SELECT 1 FROM order_line o WHERE o.order_id = s.order_id AND o.line_id = s.line_id
)
