from sqlalchemy import create_engine
from sqlalchemy import MetaData, Table, Column, Integer, String
import get_team_trxns as get_team_trxns
from sqlalchemy import text
import time


start_time = time.time()
teams_df = get_team_trxns.get_team_trxns()

engine = create_engine('postgresql://postgres:wian1234@localhost:5432/postgres')

with engine.connect() as conn:
    conn.execute(text("DROP TABLE IF EXISTS team_transactions"))
    conn.commit()

metadata = MetaData()

team_info = Table(
    "team_transactions", metadata,
    Column("team_id", Integer, primary_key=True),
    Column("date", String, nullable=False),
    Column("action", String, nullable=False),
    Column("player_id", Integer, nullable=False),
    Column("ign", String, nullable=False),
    Column("real_name", String, nullable=False),
    Column("country", String, nullable=False),
    Column("position", String, nullable=False)
)

metadata.create_all(engine)

teams_df.to_sql(
    name = "team_transactions",
    con = engine,
    if_exists = "append",
    index = False
)

end_time = time.time()
total_time = end_time - start_time
print(f"Fetch time: {total_time} seconds")