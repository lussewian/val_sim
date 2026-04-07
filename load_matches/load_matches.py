from sqlalchemy import create_engine
from sqlalchemy import MetaData, Table, Column, Integer, String
import get_matches as get_matches
from sqlalchemy import text
import time

start_time = time.time()
matches_df = get_matches.get_matches(match_limit = 30000)

engine = create_engine('postgresql://postgres:wian1234@localhost:5432/postgres')

with engine.connect() as conn:
    conn.execute(text("DROP TABLE IF EXISTS matches_completed"))
    conn.commit()

metadata = MetaData()

employees = Table(
    "matches_completed", metadata,
    Column("match_id", Integer, primary_key=True),
    Column("team1", String, nullable=False),
    Column("team2", String, nullable=False),
    Column("event_phase", String, nullable=False),
    Column("event", String, nullable=False),
    Column("status", String, nullable=False),
    Column("date", String, nullable=False),
    Column("team1_score", Integer, nullable=False),
    Column("team2_score", Integer, nullable=False),

)
metadata.create_all(engine)

matches_df.to_sql(
    name = "matches_completed",
    con = engine,
    if_exists = "append",
    index = False
)

end_time = time.time()
total_time = end_time - start_time
print(f"Fetch time: {total_time} seconds")