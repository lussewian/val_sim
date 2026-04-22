from sqlalchemy import create_engine, Double
from sqlalchemy import MetaData, Table, Column, Integer, String
from sqlalchemy import text
import get_player_profile as get_player_profile
import pandas as pd



player_profiles = get_player_profile.get_player_profiles()

df_expanded = player_profiles['current_teams'].apply(get_player_profile.parse_team_string).apply(pd.Series)
df_current = pd.concat([player_profiles.drop(columns=['current_teams']), df_expanded], axis=1)
df_current = df_current.drop("past_teams", axis=1)

engine = create_engine('postgresql://postgres:wian1234@localhost:5432/postgres')

with engine.connect() as conn:
    conn.execute(text("DROP TABLE IF EXISTS player_profile_current"))
    conn.commit()

metadata = MetaData()

player_current = Table(
    "player_profile_current", metadata,
    Column("player_id", Integer, primary_key=True),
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

df_current.to_sql(
    name = "player_profile_current",
    con = engine,
    if_exists = "append",
    index = False
)