# Data dictionary and grain

All records are fictional. Monetary values are expressed as integer USD cents and all quantities use the same unit (each). No currency conversion or unit conversion is required for this fixture.

| Logical table | Grain / key | Meaning |
|---|---|---|
| customer | customer_id | Customer description and reporting market |
| product | product_id | Product description and category |
| order_line | order_id + line_id | One ordered product line (normalized from two feeds) |
| shipment_event | event_id | A partial or complete shipment against an order line |
| fulfillment | order_id + line_id | Enriched order line with cumulative shipped quantity |

## Normalized order feed mapping

| Canonical field | Americas | International | Suggested type |
|---|---|---|---|
| order_id | order_id | document | NVARCHAR(20) |
| line_id | line_id | item | INTEGER |
| customer_id | customer_id | buyer | NVARCHAR(20) |
| product_id | product_id | sku | NVARCHAR(20) |
| ordered_qty | ordered_qty | quantity | INTEGER |
| unit_price_cents | unit_price_cents | price_cents | INTEGER |
| order_date | order_date | placed_on | DATE |

Customer fields: `customer_id`, `customer_name`, `market` (AMER, EMEA, APAC).
Product fields: `product_id`, `product_name`, `category`.
Shipment event fields: `event_id`, `order_id`, `line_id`, `shipped_qty`, `event_date`.

## Business measures

- Order value (cents) = ordered quantity × unit price (cents).
- Shipped quantity = sum of shipment events per composite order-line key.
- Open quantity = ordered quantity − shipped quantity. Negative values are exceptions, not silently clamped.
- Fulfillment percentage = 100 × total shipped / total ordered, returning NULL for zero denominator.
- Distinct orders are not equivalent to line count; order ID repeats across items.

## Fixture expectations

| Market | Lines | Ordered | Shipped | Open | Value (USD cents) |
|---|---:|---:|---:|---:|---:|
| AMER | 6 | 60 | 49 | 11 | 76,000 |
| EMEA | 3 | 23 | 23 | 0 | 42,500 |
| APAC | 3 | 30 | 12 | 18 | 34,500 |
| Total | 12 | 113 | 84 | 29 | 153,000 |

There are 6 customers, 6 products, 12 order lines, 12 shipment events, and 2 order lines without shipment events. Multiple shipment events may refer to a single line, so directly joining events risks duplicating order value.
