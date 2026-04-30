from db import get_connection

def test():
    conn = get_connection()
    print("Connected successfully!")

    cur = conn.cursor()
    cur.execute("SELECT version();")

    result = cur.fetchone()
    print("DB version:", result)

    cur.close()
    conn.close()

if __name__ == "__main__":
    test()