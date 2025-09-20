import pandas as pd
import oracledb as db
from sqlalchemy import create_engine

class Database:

    # connection info
    USER = 'lsod'
    PASSWORD = 'password'
    DSN = 'localhost/XEPDB1'

    # static connection to use throughout files
    conn = None

    # sqlalchemy engine to read sql into dataframe
    engine = None

    @staticmethod
    def get_engine() -> create_engine:
        if (Database.engine == None):
            Database.engine = create_engine(f"oracle+oracledb://{Database.USER}:{Database.PASSWORD}@localhost:1521/?service_name=XEPDB1")
        return Database.engine
    
    @staticmethod
    def get_conn() -> db.Connection:
        if (Database.conn == None):
            Database.conn = db.connect(user=Database.USER, password=Database.PASSWORD, dsn=Database.DSN)
        return Database.conn
    
# df = pd.read_sql("SELECT * FROM player", Database.get_engine())
# print(df.head())