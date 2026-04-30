import psycopg2

def get_connection():
    conn = psycopg2.connect(
        dbname="postgres",
        user="postgres.aoljhoxmvryslpgxkpvj",  # ✔ correct
        password="Hemu@8555041383",                  # ✔ your password
        host="aws-0-eu-west-1.pooler.supabase.com",
        port="6543",                           # ⚠️ FIXED
        sslmode="require"
    )
    return conn