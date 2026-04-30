from ingestion.fetch_crypto import fetch_crypto
from storage.db import get_connection

def insert_data():
    print("Connecting to DB...")
    conn = get_connection()
    cur = conn.cursor()

    print("Fetching crypto data...")
    data = fetch_crypto()

    for row in data:
        print("Inserting:", row)

        cur.execute(
            """
            INSERT INTO crypto_prices (coin, price, timestamp)
            VALUES (%s, %s, %s)
            """,
            (row["coin"], row["price"], row["timestamp"])
        )

    conn.commit()
    print("Data inserted successfully!")

    cur.close()
    conn.close()


if __name__ == "__main__":
    insert_data()