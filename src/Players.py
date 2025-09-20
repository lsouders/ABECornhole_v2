import pandas as pd
from Database import Database as db

class Players:
    
    @staticmethod
    def get_players() -> pd.DataFrame:
        engine = db.get_engine()
        sql = 'SELECT * from player'
        df = pd.read_sql(sql, con=engine)
        return df
    
    @staticmethod
    def add_player(name: str) -> int:
        conn = db.get_conn()
        cursor = conn.cursor()
        sql = f'INSERT INTO player (name) values (:1)'
        cursor.execute(sql, [name])
        conn.commit()
        return
    
    @staticmethod
    def get_player(name) -> int:
        df = Players.get_players()
        index = df[df['Name'] == name]
        return int(index.iloc[0, 1]) if len(index) > 0 else -1
    
    @staticmethod
    def get_player_by_index(index: int) -> str:
        df = Players.get_players()
        name = df[df['Index'] == index]
        return name.iloc[0, 0] if len(name) > 0 else ''
    

# Players.get_players()
# Players.add_player('Test')