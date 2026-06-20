import requests

# GET request to OpenLigaDB for Bundesliga standings
url = 'https://api.openligadb.de/getbltable/bl1/2024'

response = requests.get(url)

# Parse the JSON
standings = response.json()

# Print a formatted Bundesliga table
print("🇩🇪 Bundesliga Standings 2024/25")
print(f"\n{'Pos':<5} {'Team':<30} {'MP':<5} {'W':<5} {'D':<5} {'L':<5} {'GF':<5} {'GA':<5} {'GD':<5} {'Pts'}")
print('-' * 75)

for pos, team in enumerate(standings, start=1):
    name    = team['teamName']
    played  = team['matches']
    won     = team['won']
    draw    = team['draw']
    lost    = team['lost']
    gf      = team['goals']
    ga      = team['opponentGoals']
    gd      = team['goalDiff']
    pts     = team['points']

    print(f"{pos:<5} {name:<30} {played:<5} {won:<5} {draw:<5} {lost:<5} {gf:<5} {ga:<5} {gd:<5} {pts}")
