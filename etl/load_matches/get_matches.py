import vlrdevapi as vlr
import pandas as pd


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
    #matches_df = matches_df[matches_df['event'].str.contains("VCT|Masters|Champions", na=False)]
    matches_df = matches_df.reset_index()
    matches_df = matches_df.drop("index", axis=1)
    matches_df["date"] = pd.to_datetime(matches_df["date"]).dt.date

    return matches_df



