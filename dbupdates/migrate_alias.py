import pandas as pd
import oracledb

# Oracle connection info
user = 'lsod'
password = 'password'
dsn = 'localhost/XEPDB1'

# LOAD CSV
df = pd.read_csv('dbupdates\\data\\Alias.csv')

# CONNECT TO ORACLE
conn = oracledb.connect(user=user, password=password, dsn=dsn)
cursor = conn.cursor()

# INSERT DATA
for i, row in df.iterrows():
    cursor.execute(f"""
        INSERT INTO alias (alias_id, alias, player_id)
        VALUES (:1, :2, :3)
    """, (i, row['Alias'], row['Index']))

# COMMIT AND CLOSE
conn.commit()
cursor.close()
conn.close()

print(f'Loaded {len(df)} rows into alias table.')