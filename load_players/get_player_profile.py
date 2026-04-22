import vlrdevapi as vlr
import pandas as pd
import re


def parse_team_string(s):
    # Extract all key='value' or key=123 pairs
    return dict(re.findall(r"(\w+)='?([^,')\s]+)'?", str(s)))

def get_player_profiles():
    players = pd.DataFrame()

    for ii in range(1, 63598):
        profile = vlr.players.profile(player_id=ii)
        if profile:
            df = pd.DataFrame([profile.__dict__])
            df = df.drop("socials", axis=1)
            df = df.drop("avatar_url", axis=1)

            players = pd.concat([players, df])

    return players

player_profiles = get_player_profiles()



df_expanded = player_profiles['past_teams'].apply(parse_team_string).apply(pd.Series)
df_past = pd.concat([player_profiles.drop(columns=['past_teams']), df_expanded], axis=1)

df_past = df_past.drop("current_teams", axis=1)

df_past.to_csv('players_profile_past_teams.csv', index=False)
df_current.to_csv('players_profile_current_teams.csv', index=False)