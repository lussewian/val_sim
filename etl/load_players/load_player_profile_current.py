
from sqlalchemy import MetaData, Table, Column, Integer, String
from sqlalchemy import text
import get_player_profile.get_player_profiles as get_player_profiles
from utility_functions.sql_db_connect import sql_create_engine
import time
import pandas as pd


def run_load_player_profile():

    print("Running load_player_profile_current.py")

    engine = sql_create_engine("valorant")

    start_time = time.time()

    with engine.connect() as conn:
        conn.execute(text("DROP TABLE IF EXISTS player_profile_current"))
        conn.commit()

    metadata = MetaData()

    player_current = Table(
        "player_profile_current", metadata,
        Column("player_id", Integer, primary_key=True, autoincrement=False),
        Column("handle", String, nullable=True),
        Column("real_name", String, nullable=True),
        Column("country", String, nullable=True),
        Column("aliases", String, nullable=True),
        Column("role", String, nullable=True),
        Column("id", Integer, nullable=True),
        Column("name", String, nullable=True),
        Column("joined_date", String, nullable=True),
        Column("left_date", String, nullable=True)
    )

    metadata.create_all(engine)

    player_profiles = get_player_profile.get_player_profiles()

    df_expanded = player_profiles['current_teams'].apply(get_player_profile.parse_team_string).apply(pd.Series)
    df_current = pd.concat([player_profiles.drop(columns=['current_teams']), df_expanded], axis=1)
    df_current = df_current.drop("past_teams", axis=1)

    df_current.to_sql(
        name = "player_profile_current",
        con = engine,
        if_exists = "append",
        index = False
    )

    print("Loading player profiles completed")
    end_time = time.time()
    total_time = end_time - start_time
    print(f"Fetch time: {total_time} seconds")

run_load_player_profile()