from load_matches.load_matches import run_load_matches
from load_teams.load_teams_info import run_load_teams_info

def main():
    print("Starting ETL pipeline...")

    run_load_matches()
    run_load_teams_info()

    print("ETL pipeline finished successfully")

if __name__ == "__main__":
    main()