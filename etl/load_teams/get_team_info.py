import vlrdevapi as vlr
import pandas as pd

def get_team_info():
    teams_df = pd.DataFrame()

    for ii in range(2, 20999):
        team_info = vlr.teams.info(team_id=ii)
        if team_info:
            df = pd.DataFrame([team_info.__dict__])
            teams_df = pd.concat([teams_df, df])

    teams_df = teams_df.drop("socials", axis=1)
    teams_df = teams_df.drop("logo_url", axis=1)

    teams_df[["previous_team_id", "previous_team_name"]] = teams_df["previous_team"].str.extract(
        r"team_id=(\d+), name='([^']+)'"
    )
    teams_df["previous_team_id"] = pd.to_numeric(teams_df["previous_team_id"], errors="coerce")

    teams_df[["current_team_id", "current_team_name"]] = teams_df["current_team"].str.extract(
        r"team_id=(\d+), name='([^']+)'"
    )
    teams_df["current_team_id"] = pd.to_numeric(teams_df["current_team_id"], errors="coerce")

    teams_df = teams_df.drop("previous_team", axis=1)
    teams_df = teams_df.drop("current_team", axis=1)

    return teams_df