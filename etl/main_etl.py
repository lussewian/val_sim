import sys
from pathlib import Path

project_root = Path(__file__).resolve().parents[1]
sys.path.append(str(project_root))

from load_matches.load_matches import run_load_matches
from load_teams.load_teams_info import run_load_teams_info
from load_teams.load_team_trxns import run_load_team_trxns

def main():
    print("Starting ETL pipeline...")

    run_load_matches()
    run_load_teams_info()
    run_load_team_trxns()

    print("ETL pipeline finished successfully")

if __name__ == "__main__":
    main()