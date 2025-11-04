tables_to_copy = {
    'employees': ['id', 'name'],
    'departments': ['dept_id', 'dept_name']
}

for table, columns in tables_to_copy.items():
    cols = ', '.join(columns)
    df = pd.read_sql_query(f"SELECT {cols} FROM {table}", source_conn)
    df.to_sql(table, target_conn, if_exists='replace', index=False)
