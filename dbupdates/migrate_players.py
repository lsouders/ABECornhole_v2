import pandas as pd
import oracledb

# Oracle connection info
user = 'lsod'
password = 'password'
dsn = 'localhost/XEPDB1'

# LOAD CSV
df = pd.read_csv('dbupdates\\data\\Players.csv')

# CONNECT TO ORACLE
conn = oracledb.connect(user=user, password=password, dsn=dsn)
cursor = conn.cursor()

# INSERT DATA
for i, row in df.iterrows():
    cursor.execute(f"""
        INSERT INTO player (player_id, name)
        VALUES (:1, :2)
    """, (row['Index'], row['Name']))

# COMMIT AND CLOSE
conn.commit()
cursor.close()
conn.close()

print(f'Loaded {len(df)} rows into player table.')