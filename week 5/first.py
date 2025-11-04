import pandas as pd
import pyarrow.parquet as pq
import pyarrow as pa
import fastavro
import sqlite3

# Connect to DB
conn = sqlite3.connect('db file')
df = pd.read_sql_query("SELECT * FROM your_table", conn)

# Save as CSV
df.to_csv('data.csv', index=False)

# Save as Parquet
table = pa.Table.from_pandas(df)
pq.write_table(table, 'data.parquet')

# Save as Avro
records = df.to_dict(orient='records')
schema = {
    'doc': 'test schema',
    'name': 'test',
    'namespace': 'test.avro',
    'type': 'record',
    'fields': [{'name': col, 'type': 'string'} for col in df.columns]
}
with open('data.avro', 'wb') as out:
    fastavro.writer(out, schema, records)
