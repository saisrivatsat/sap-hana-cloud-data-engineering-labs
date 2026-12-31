"""Deterministic portable checks of the synthetic fulfillment model."""
from pathlib import Path
import csv
import sqlite3

ROOT = Path(__file__).resolve().parents[1]

def read(name):
    with (ROOT / "data" / name).open(newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))

def sql(name):
    return (ROOT / "sql" / name).read_text(encoding="utf-8").strip().rstrip(";")

def build_db():
    db = sqlite3.connect(":memory:")
    db.execute("PRAGMA foreign_keys = ON")
    db.executescript("""
        CREATE TABLE customer(customer_id TEXT PRIMARY KEY, customer_name TEXT NOT NULL, market TEXT NOT NULL);
        CREATE TABLE product(product_id TEXT PRIMARY KEY, product_name TEXT NOT NULL, category TEXT NOT NULL);
        CREATE TABLE order_line(
            order_id TEXT NOT NULL, line_id INTEGER NOT NULL,
            customer_id TEXT NOT NULL REFERENCES customer(customer_id),
            product_id TEXT NOT NULL REFERENCES product(product_id),
            ordered_qty INTEGER NOT NULL CHECK(ordered_qty > 0),
            unit_price_cents INTEGER NOT NULL CHECK(unit_price_cents >= 0),
            order_date TEXT NOT NULL, PRIMARY KEY(order_id,line_id));
        CREATE TABLE shipment_event(
            event_id TEXT PRIMARY KEY, order_id TEXT NOT NULL, line_id INTEGER NOT NULL,
            shipped_qty INTEGER NOT NULL CHECK(shipped_qty > 0), event_date TEXT NOT NULL,
            FOREIGN KEY(order_id,line_id) REFERENCES order_line(order_id,line_id));
    """)
    for filename, table, cols in [
        ("customers.csv", "customer", ("customer_id","customer_name","market")),
        ("products.csv", "product", ("product_id","product_name","category")),
    ]:
        db.executemany(f"INSERT INTO {table} VALUES (?,?,?)",
                       [tuple(row[c] for c in cols) for row in read(filename)])
    normalized_cols = ("order_id","line_id","customer_id","product_id","ordered_qty","unit_price_cents","order_date")
    intl_cols = ("document","item","buyer","sku","quantity","price_cents","placed_on")
    amer = [tuple(r[key] for key in normalized_cols) for r in read("orders_americas.csv")]
    intl = [tuple(r[key] for key in intl_cols) for r in read("orders_international.csv")]
    db.executemany("INSERT INTO order_line VALUES (?,?,?,?,?,?,?)", amer + intl)
    db.executemany("INSERT INTO shipment_event VALUES (?,?,?,?,?)",
                   [tuple(r[k] for k in ("event_id","order_id","line_id","shipped_qty","event_date"))
                    for r in read("shipment_events.csv")])
    db.execute("CREATE VIEW fulfillment AS " + sql("01_fulfillment_model.sql"))
    return db

def validate(db):
    def one(query):
        return db.execute(query).fetchone()[0]
    assert one("SELECT COUNT(*) FROM order_line") == 12
    assert one("SELECT COUNT(*) FROM fulfillment") == 12, "Join changed grain"
    assert one("SELECT COUNT(*) FROM shipment_event") == 12
    assert one("SELECT COUNT(*) FROM fulfillment WHERE shipped_qty=0") == 2
    assert one("SELECT COUNT(*) FROM fulfillment WHERE open_qty < 0") == 0
    assert one("SELECT SUM(ordered_qty) FROM fulfillment") == 113
    assert one("SELECT SUM(shipped_qty) FROM fulfillment") == 84
    assert one("SELECT SUM(open_qty) FROM fulfillment") == 29
    assert one("SELECT SUM(order_value_cents) FROM fulfillment") == 153000
    assert one("SELECT SUM(ordered_qty * unit_price_cents) FROM order_line") == 153000
    assert db.execute(sql("04_quality_exceptions.sql")).fetchall() == []
    summary = db.execute(sql("03_market_summary.sql")).fetchall()
    assert [row[:-1] for row in summary] == [
        ("AMER", 6, 60, 49, 11, 76000),
        ("APAC", 3, 30, 12, 18, 34500),
        ("EMEA", 3, 23, 23, 0, 42500),
    ]
    ranks = db.execute(sql("02_top_products.sql")).fetchall()
    assert ranks == [
        ("AMER", "P01", 40000, 1), ("AMER", "P05", 14000, 2),
        ("APAC", "P04", 18000, 1), ("APAC", "P06", 13500, 2),
        ("EMEA", "P01", 20000, 1), ("EMEA", "P05", 17500, 2),
    ]
    assert {row[0] for row in ranks} == {"AMER","EMEA","APAC"}
    # First rank must have the highest aggregate value in each market.
    for market in ("AMER","EMEA","APAC"):
        top = max(r[2] for r in ranks if r[0] == market)
        assert all(r[2] == top for r in ranks if r[0] == market and r[3] == 1)
    # Prove the quality query detects a realistic overshipment without altering the baseline.
    db.execute("SAVEPOINT quality_test")
    db.execute("INSERT INTO shipment_event VALUES ('TEST','A100',1,1,'2026-10-11')")
    assert ("A100", 1, "OVER_SHIPPED") in db.execute(sql("04_quality_exceptions.sql")).fetchall()
    db.execute("ROLLBACK TO quality_test")
    db.execute("RELEASE quality_test")
    print("PASS: keys, references, grain, reconciliation, exceptions, and rank checks")
    print("market | lines | ordered | shipped | open | value_cents | fulfillment_pct")
    for row in summary:
        print(*row[:-1], f"{row[-1]:.2f}", sep=" | ")
    print("\nTop products by market:")
    for row in ranks:
        print(*row, sep=" | ")

if __name__ == "__main__":
    with build_db() as connection:
        validate(connection)
