import os, time, random
import psycopg2

PG_HOST = os.getenv("PG_HOST", "localhost")
PG_PORT = int(os.getenv("PG_PORT", "5432"))
PG_DB = os.getenv("PG_DB", "prod")
PG_USER = os.getenv("PG_USER", "produser")
PG_PASSWORD = os.getenv("PG_PASSWORD", "prodpass")

def main():
    conn = psycopg2.connect(host=PG_HOST, port=PG_PORT, dbname=PG_DB, user=PG_USER, password=PG_PASSWORD)
    conn.autocommit = True
    cur = conn.cursor()
    print("Seeding random well_tests rows. Ctrl+C to stop.")
    while True:
        oil = random.random() * 600.0
        gas = random.random() * 2500.0
        water = random.random() * 400.0
        tp = random.random() * 2500.0
        cp = random.random() * 3500.0
        cur.execute("""
            INSERT INTO public.well_tests (well_id, oil_rate, gas_rate, water_rate, tubing_pressure, casing_pressure)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (f"WELL-{random.randint(1,10)}", oil, gas, water, tp, cp))
        time.sleep(2)

if __name__ == "__main__":
    main()
