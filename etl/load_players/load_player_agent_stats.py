from sqlalchemy import create_engine, Double
from sqlalchemy import MetaData, Table, Column, Integer, String
import get_players_agent_stats as get_players_agent_stats
from sqlalchemy import text
import time

start_time = time.time()
players_agent_stats = get_players_agent_stats.get_player_agent_stats()

players_agent_stats.to_csv('players_agent_stats.csv', index=False)

engine = create_engine('postgresql://postgres:wian1234@localhost:5432/postgres')

with engine.connect() as conn:
    conn.execute(text("DROP TABLE IF EXISTS players_agent_stats"))
    conn.commit()

metadata = MetaData()

team_info = Table(
    "players_agent_stats", metadata,
    Column("player_id", Integer, primary_key=True),
    Column("agent", String, nullable=True),
    Column("usage_count", Integer, nullable=True),
    Column("usage_percent", Double, nullable=True),
    Column("rounds_played", Integer, nullable=True),
    Column("rating", Double, nullable=True),
    Column("acs", Double, nullable=True),
    Column("kd", Double, nullable=True),
    Column("adr", Double, nullable=True),
    Column("kast", Double, nullable=True),
    Column("kpr", Double, nullable=True),
    Column("apr", Double, nullable=True),
    Column("fkpr", Double, nullable=True),
    Column("fdpr", Double, nullable=True),
    Column("kills", Integer, nullable=True),
    Column("deaths", Integer, nullable=True),
    Column("assists", Integer, nullable=True),
    Column("first_kills", Integer, nullable=True),
    Column("first_deaths", Integer, nullable=True),

)

metadata.create_all(engine)

players_agent_stats.to_sql(
    name = "players_agent_stats",
    con = engine,
    if_exists = "append",
    index = False
)

end_time = time.time()
total_time = end_time - start_time
print(f"Fetch time: {total_time} seconds")