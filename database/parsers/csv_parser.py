from pathlib import Path
import sqlite3
from unidecode import unidecode

script_dir = Path(__file__).parent
file_path = script_dir / "EAFC26-Men.csv"
db_path = script_dir.parent / "data" / "tournament.db"
db_path.parent.mkdir(parents=True, exist_ok=True)


def create_table_query():
    with open (file_path, "r") as file:
        header = file.readline().split(",")
        data_example = file.readline().split(",")
        query = "CREATE TABLE players ("
        
        for i in range(len(header)):
            data_type = ""
            try:
                int(data_example[i])
                data_type = "INTEGER NOT NULL"
            except ValueError:
                data_type = "TEXT NOT NULL"    

            query += f"{header[i].lower().replace(" ", "_")} {data_type}, "

        query += "futbin_rating REAL, min_cost INTEGER NOT NULL);"
        return query            

def create_table_players():
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute("DROP TABLE IF EXISTS players")
    cursor.execute(create_table_query())
    conn.commit()
    conn.close()

def get_player_names():
    with open (file_path, "r") as file:
        player_names = []
        string = file.readline()
        while string:
            string = file.readline().split(",")
            try:
                player_names.append(string[2])
            except IndexError:
                break
        return player_names

def get_goalkeepers_top_five_leagues():
    with open (file_path, "r") as file:
        player_names = []
        string = file.readline()
        while string:
            string = file.readline().split(",")
            try:
                if string[40] == "GK" and string[49] in ["Premier League", "LALIGA EA SPORTS", "Bundesliga", "Serie A Enilive", "Ligue 1 McDonald's"]:
                    player_names.append(string[2])
            except IndexError:
                break
        return player_names
