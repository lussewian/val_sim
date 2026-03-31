import pandas as pd
from sqlalchemy import create_engine
import time
from load_matches.get_matches import get_matches

matches_df = get_matches(match_limit = 27000)
engine = create_engine('postgresql://postgres:postgresql@localhost:5432/postgres')


matches_df.to_sql(
    name = "matches_completed",
    con = engine,
    if_exists = "append",
    index = False
)


