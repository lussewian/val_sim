import vlrdevapi as vlr
import pandas as pd

def get_team_trxns():
    trxns_df = pd.DataFrame()

    for ii in range(2, 20999):
        trxns = vlr.teams.transactions(team_id=ii)

        if trxns:
            df = pd.DataFrame(trxns)
            df["team_id"] = ii
            trxns_df = pd.concat([trxns_df, df], ignore_index=True)

    if "reference_url" in trxns_df.columns:
        trxns_df = trxns_df.drop("reference_url", axis=1)

    return trxns_df