import vlrdevapi as vlr
import pandas as pd

def get_team_info():
    teams_df = pd.DataFrame()

    for ii in range(2, 20999):
        print(f"Team: {ii}")
        team_info = vlr.teams.info(team_id=ii)
        if team_info:
            df = pd.DataFrame([team_info.__dict__])
            teams_df = pd.concat([teams_df, df])

    teams_df = teams_df.drop("socials", axis=1)
    teams_df = teams_df.drop("logo_url", axis=1)

    return teams_df