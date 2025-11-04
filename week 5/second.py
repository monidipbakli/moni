source_conn = sqlite3.connect('source.db')
target_conn = sqlite3.connect('target.db')

tables = source_conn.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()

for (table_name,) in tables:
    df = pd.read_sql_query(f"SELECT * FROM {table_name}", source_conn)
    df.to_sql(table_name, target_conn, if_exists='replace', index=False)
