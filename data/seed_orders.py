"""
Script de génération des données de test pour l'atelier 1.
Crée une base DuckDB avec des anomalies intentionnelles.
Usage : python dbt_project/data/seed_orders.py
"""
import duckdb
import random
from datetime import datetime, timedelta

conn = duckdb.connect("data/orders.duckdb")

conn.execute("""
    CREATE SCHEMA IF NOT EXISTS raw;

    CREATE OR REPLACE TABLE raw.orders (
        id          INTEGER,
        customer_id INTEGER,
        status      VARCHAR,
        amount      DOUBLE,
        created_at  VARCHAR
    );
""")

statuses_valid   = ["pending", "shipped", "delivered", "cancelled"]
statuses_invalid = ["PENDING", " shipped", "Delivered", "unknown", None]

random.seed(42)
rows = []

for i in range(1, 501):
    order_id    = i
    customer_id = random.randint(1, 100) if i != 42 else None       # null customer_id
    amount      = round(random.uniform(5, 500), 2)
    created_at  = (datetime(2024, 1, 1) + timedelta(days=random.randint(0, 365))).isoformat()

    # Anomalies intentionnelles
    if i in (10, 20, 30):
        order_id = None                                              # null order_id
    if i in (50, 51, 52):
        amount = -abs(amount)                                        # montant négatif
    if i in (60, 61):
        amount = None                                                # montant null
    if i in (70, 71, 72):
        created_at = (datetime(2026, 6, 1) + timedelta(days=i)).isoformat()  # date future
    if i <= 10:
        status = random.choice(statuses_invalid)                     # statuts invalides
    else:
        status = random.choice(statuses_valid)

    rows.append((order_id, customer_id, status, amount, created_at))

conn.executemany("INSERT INTO raw.orders VALUES (?, ?, ?, ?, ?)", rows)

total = conn.execute("SELECT COUNT(*) FROM raw.orders").fetchone()[0]
nulls = conn.execute("SELECT COUNT(*) FROM raw.orders WHERE id IS NULL").fetchone()[0]
neg   = conn.execute("SELECT COUNT(*) FROM raw.orders WHERE amount < 0").fetchone()[0]
fut   = conn.execute("SELECT COUNT(*) FROM raw.orders WHERE created_at > '2025-01-01'").fetchone()[0]

print(f"Base creee : {total} commandes")
print(f"  - order_id NULL     : {nulls}")
print(f"  - amount negatif    : {neg}")
print(f"  - date future       : {fut}")

conn.close()
