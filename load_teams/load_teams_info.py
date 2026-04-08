from sqlalchemy import create_engine
from sqlalchemy import MetaData, Table, Column, Integer, String
import get_team_info as get_team_info
from sqlalchemy import text
import time


start_time = time.time()
teams_df = get_team_info.get_team_info()

#teams_df.to_csv('team_info.csv', index=False)

engine = create_engine('postgresql://postgres:wian1234@localhost:5432/postgres')

with engine.connect() as conn:
    conn.execute(text("DROP TABLE IF EXISTS team_info"))
    conn.commit()

metadata = MetaData()

team_info = Table(
    "team_info", metadata,
    Column("team_id", Integer, primary_key=True),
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

teams_df.to_sql(
    name = "team_info",
    con = engine,
    if_exists = "append",
    index = False
)

end_time = time.time()
total_time = end_time - start_time
print(f"Fetch time: {total_time} seconds")