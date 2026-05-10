from utility_functions.sql_db_connect import sql_create_engine


starting_elo = 1000
k = 30

def expected_score(elo_a, elo_b):
    e = 1 / (10 ** ((elo_a - elo_b)/400))
    return e

def update_elo(elo, actual_score, expected_score, k):
    new_elo = elo + k * (actual_score - expected_score)
    return new_elo

engine = sql_create_engine("valorant")


'''
for team in teams:
    filter dataframe = team
    sort by date

    match_history dataframe
    for match in match_history:
        expected_score
        update_elo

'''

