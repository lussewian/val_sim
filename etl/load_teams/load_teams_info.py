from sqlalchemy import MetaData, Table, Column, Integer, String
import get_team_info as get_team_info
from utility_functions.sql_db_connect import sql_create_engine
from sqlalchemy import text
import time

def run_load_teams_info():

    start_time = time.time()

    print("Running load_teams_info.py")

    engine = sql_create_engine("valorant")

    with engine.connect() as conn:
        conn.execute(text("DROP TABLE IF EXISTS team_info"))
        conn.commit()

    metadata = MetaData()

    team_info = Table(
        "team_info", metadata,
        Column("team_id", Integer, primary_key=True, autoincrement=False),
        Column("name", String, nullable=True),
        Column("tag", String, nullable=True),
        Column("country", String, nullable=False),
        Column("is_active", String, nullable=False),
        Column("previous_team_id", Integer, nullable=True),
        Column("previous_team_name", String, nullable=True),
        Column("current_team_id", Integer, nullable=True),
        Column("current_team_name", String, nullable=True),
    )

    metadata.create_all(engine)

    print("Getting team info...")

    teams_df = get_team_info.get_team_info()

    teams_df.to_sql(
        name = "team_info",
        con = engine,
        if_exists = "append",
        index = False
    )

    print("Loading team info completed")
    end_time = time.time()
    total_time = end_time - start_time
    print(f"Fetch time: {total_time} seconds")

run_load_teams_info()