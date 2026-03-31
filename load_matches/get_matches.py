import vlrdevapi as vlr
import pandas as pd
import time
from sqlalchemy import create_engine

def get_matches(match_limit):
    matches = vlr.matches.completed(limit = match_limit)
    matches_df = pd.DataFrame(matches)

    team_name = matches_df["team1"].apply(pd.Series)
    matches_df["team1"] = team_name.iloc[:,0]
    matches_df["team1_score"] = team_name.iloc[:,3]
    team_name = matches_df["team2"].apply(pd.Series)
    matches_df["team2"] = team_name.iloc[:,0]
    matches_df["team2_score"] = team_name.iloc[:,3]

    matches_df = matches_df.drop("time", axis = 1)
    matches_df = matches_df[matches_df['status'] == 'completed']
    matches_df = matches_df[matches_df['event'].str.contains("VCT|Masters|Champions", na=False)]
    matches_df = matches_df.reset_index()

    return matches_df
start_time = time.time()
matches_df = get_matches(match_limit = 27000)
matches_df.to_csv("matches.csv", index = False)
'''
engine = create_engine('postgresql://postgres:wian1234@localhost:5432/postgres')

matches_df.to_sql(
    name = "matches_completed",
    con = engine,
    if_exists = "append",
    index = False
)
'''

end_time = time.time()
total_time = end_time - start_time # calculate the time
print(f"Fetch time: {total_time} seconds")
