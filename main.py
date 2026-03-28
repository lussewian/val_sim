import vlrdevapi as vlr
import json
import pandas as pd
pd.set_option('display.max_columns', None)


matches = vlr.matches.completed(limit = 5)

matches = pd.DataFrame(matches)
matches.head()

print(matches)


for m in matches:
    print(m.event, ' - ', m.team1, 'vs', m.team2)


matches = json.loads(matches)
df = pd.DataFrame(matches)
