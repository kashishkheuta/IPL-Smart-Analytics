teams = {
    "CSK": {"wins": 9, "matches": 14},
    "MI": {"wins": 8, "matches": 14},
    "RCB": {"wins": 7, "matches": 14},
    "KKR": {"wins": 10, "matches": 14}
}

for team, stats in teams.items():

    wins = stats["wins"]
    matches = stats["matches"]

    percentage = (wins / matches) * 100

    print("Team:", team)
    print("Wins:", wins)
    print("Win Percentage:", round(percentage, 2), "%")
    print("--------------------")