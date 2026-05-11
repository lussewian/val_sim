import sys
from pathlib import Path

from etl.load_players.load_player_agent_stats import run_load_player_agent_stats

project_root = Path(__file__).resolve().parents[1]
sys.path.append(str(project_root))

from load_matches.load_matches import run_load_matches
from load_teams.load_teams_info import run_load_teams_info
from load_teams.load_team_trxns import run_load_team_trxns
from load_players.load_player_profile_current import run_load_player_profile
from load_players.load_player_agent_stats import run_load_player_agent_stats

def main():
    print("Starting ETL pipeline...")

    run_load_matches()
    run_load_teams_info()
    run_load_team_trxns()
    run_load_player_profile()
    run_load_player_agent_stats()

    print("ETL pipeline finished successfully")

if __name__ == "__main__":
    main()