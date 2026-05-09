from sqlalchemy import create_engine
from sqlalchemy import MetaData, Table, Column, Integer, String
import get_team_trxns as get_team_trxns
from sqlalchemy import text
import time


start_time = time.time()
trxns_df = get_team_trxns.get_team_trxns()
#trxns_df["date"] = trxns_df["date"].fillna(pd.Timestamp("1900-01-01"))

#trxns_df.to_csv('team_trxns.csv', index=False)

engine = create_engine('postgresql://postgres:wian1234@localhost:5432/postgres')

with engine.connect() as conn:
    conn.execute(text("DROP TABLE IF EXISTS team_transactions"))
    conn.commit()

metadata = MetaData()

team_info = Table(
    "team_transactions", metadata,
    Column("team_id", Integer, nullable=False),
    Column("date", String, nullable=True),
    Column("action", String, nullable=True),
    Column("player_id", Integer, nullable=True),
    Column("ign", String, nullable=True),
    Column("real_name", String, nullable=True),
    Column("country", String, nullable=True),
    Column("position", String, nullable=True)
)

metadata.create_all(engine)

trxns_df.to_sql(
    name = "team_transactions",
    con = engine,
    if_exists = "append",
    index = False
)

end_time = time.time()
total_time = end_time - start_time
print(f"Fetch time: {total_time} seconds")