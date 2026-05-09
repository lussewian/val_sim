from sqlalchemy import MetaData, Table, Column, Integer, String, Date
import get_matches as get_matches
from utility_functions.sql_db_connect import sql_create_engine
from sqlalchemy import text
import time

def run_load_matches():

    print("Running load_matches.py")

    engine = sql_create_engine("valorant")

    start_time = time.time()

    with engine.connect() as conn:
        conn.execute(text("DROP TABLE IF EXISTS matches_completed"))
        conn.commit()

    metadata = MetaData()

    matches = Table(
        "matches_completed", metadata,
        Column("match_id", Integer, primary_key=True, autoincrement=False),
        Column("team1", String, nullable=False),
        Column("team2", String, nullable=False),
        Column("event_phase", String, nullable=False),
        Column("event", String, nullable=False),
        Column("status", String, nullable=False),
        Column("date", Date, nullable=False),
        Column("team1_score", Integer, nullable=True),
        Column("team2_score", Integer, nullable=True),
    )
    metadata.create_all(engine)

    print("Getting matches...")

    matches_df = get_matches.get_matches(match_limit = 30000)
    matches_df.to_sql(
        name = "matches_completed",
        con = engine,
        if_exists = "append",
        index = False
    )

    print("Loading matches completed")
    end_time = time.time()
    total_time = end_time - start_time
    print(f"Fetch time: {total_time} seconds")