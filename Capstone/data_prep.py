import pandas as pd
import statistics

data = []


for year in range(2015,2026):

    #To match the file name of data
    next_year = (year + 1) % 100
    path = f"premier_league_data/Premier_League_{year}-{next_year}.csv"
    df = pd.read_csv(path)
    df["Season"] = year
    data.append(df)

data = pd.concat(data,ignore_index=True)
keep_columns=['Season','Date','HomeTeam','AwayTeam','FTHG','FTAG','FTR','HTHG','HTAG','HTR','Referee','HS','AS','HST','AST','B365H','B365D','B365A']
data = data[keep_columns]
data = data.dropna()
history = {}
history_goals = {}
history_home_only_5 = {}
history_away_only_5 = {}
history_h2h = {}

home_5_points=[]
away_5_points=[]
home_only_5_points = []
away_only_5_points = []
home_5_goals_scored = []
away_5_goals_scored = []
h2h_home_points = []

for index,row in data.iterrows():
    home = row["HomeTeam"]
    away = row["AwayTeam"]
    home_goals = row["FTHG"]
    away_goals = row["FTAG"]
    FTR = row["FTR"]

    if home not in history:
        history[home] = []
    if away not in history:
        history[away] = []

    if len(history[home]) >= 5:
        #Grabs the last 5 datapoints and averages it
        home_5_points.append(statistics.mean(history[home][-5:]))
    else:
        home_5_points.append(None)

    if len(history[away]) >= 5:
        #Grabs the last 5 datapoints and averages it
        away_5_points.append(statistics.mean(history[away][-5:]))
    else:
        away_5_points.append(None)

    if FTR == "H":
        history[home].append(3)
        history[away].append(0)
    elif FTR == "A":
        history[home].append(0)
        history[away].append(3)
    elif FTR == "D":
        history[home].append(1)
        history[away].append(1)

    if home not in history_goals:
        history_goals[home] = []
    if away not in history_goals:
        history_goals[away] = []

    if len(history_goals[home]) >= 5:
        #Grabs the last 5 datapoints and averages it
        home_5_goals_scored.append(statistics.mean(history_goals[home][-5:]))
    else:
        home_5_goals_scored.append(None)

    history_goals[home].append(home_goals)

    if len(history_goals[away]) >= 5:
        #Grabs the last 5 datapoints and averages it
        away_5_goals_scored.append(statistics.mean(history_goals[away][-5:]))
    else:
        away_5_goals_scored.append(None)

    history_goals[away].append(away_goals)


    if home not in history_home_only_5:
        history_home_only_5[home] = []
    if away not in history_away_only_5:
        history_away_only_5[away] = []


    if len(history_home_only_5[home]) >= 5:
        home_only_5_points.append(statistics.mean(history_home_only_5[home][-5:]))
    else:
        home_only_5_points.append(None)


    if len(history_away_only_5[away]) >= 5:
        away_only_5_points.append(statistics.mean(history_away_only_5[away][-5:]))
    else:
        away_only_5_points.append(None)

    
    if FTR == 'A':
        history_away_only_5[away].append(3)
        history_home_only_5[home].append(0)
    elif FTR == 'D':
        history_away_only_5[away].append(1)
        history_home_only_5[home].append(1)
    elif FTR == 'H':
        history_away_only_5[away].append(0)
        history_home_only_5[home].append(3)

    if (home,away) not in history_h2h:
        history_h2h[(home, away)] = []
        history_h2h[(away, home)] = []

    #Note: Here we only check if its greater than or equal to 1 since two epl teams only play against each other twice in a season
    if len(history_h2h[(home, away)]) >= 1:
        h2h_home_points.append(statistics.mean(history_h2h[(home,away)][-5:]))
    else:
        h2h_home_points.append(1.0)

    if FTR == "H":
        history_h2h[(home, away)].append(3)
        history_h2h[(away, home)].append(0)
    elif FTR == "A":
        history_h2h[(home, away)].append(0)
        history_h2h[(away, home)].append(3)
    elif FTR == "D":
        history_h2h[(home, away)].append(1)
        history_h2h[(away, home)].append(1)



data['home_5_points'] = home_5_points
data['away_5_points'] = away_5_points
data['home_5_goals_scored'] = home_5_goals_scored
data['away_5_goals_scored'] = away_5_goals_scored
data['home_only_5_points'] = home_only_5_points
data['away_only_5_points'] = away_only_5_points
data['h2h_home_points'] = h2h_home_points
data = data.dropna().reset_index(drop=True)

final_cols = [
    'Season', 'Date', 'HomeTeam', 'AwayTeam',
    'home_5_points', 'away_5_points',
    'home_5_goals_scored', 'away_5_goals_scored',
    'home_only_5_points', 'away_only_5_points',
    'h2h_home_points', 'FTR', 'B365H', 'B365D', 'B365A'
]
data = data[final_cols]
data.to_csv("premier_league_data/filtered_data.csv",index=False)

