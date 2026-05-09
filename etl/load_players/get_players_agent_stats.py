import vlrdevapi as vlr
import pandas as pd

def get_player_agent_stats():
    agents_df = pd.DataFrame()

    for ii in range(1, 63598):
        stats = vlr.players.agent_stats(player_id=ii)
        if stats:
            df = pd.DataFrame(stats)
            df['player_id'] = ii
            agents_df = pd.concat([agents_df, df])

    agents_df = agents_df.drop("agent_image_url", axis = 1)

    return agents_df