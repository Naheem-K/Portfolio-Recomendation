import psycopg2

conn = psycopg2.connect(
    dbname='portfolio_db',
    user='portfolio_user',
    password='naheem123',
    host='localhost',
    port=5432
)

conn.autocommit = True
cur = conn.cursor()

cmds = [
    "GRANT ALL PRIVILEGES ON SCHEMA public TO portfolio_user;",
    "GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO portfolio_user;",
    "ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT ALL PRIVILEGES ON TABLES TO portfolio_user;",
]

for cmd in cmds:
    try:
        cur.execute(cmd)
        print("OK:", cmd[:40])
    except Exception as e:
        print("Note:", str(e)[:50])

cur.close()
conn.close()
print("Done!")
