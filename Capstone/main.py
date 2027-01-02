from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
import pandas as pd

df = pd.read_csv("premier_league_data/filtered_data.csv")

#Training on data of matches before 2025 and testing it on the 2025 season
train = df[df["Season"] < 2025]
test = df[df["Season"] == 2025]

features = [
    'home_5_points', 'away_5_points',
    'home_5_goals_scored', 'away_5_goals_scored',
    'home_only_5_points', 'away_only_5_points',
    'h2h_home_points'
]

x_train = train[features]
y_train = train["FTR"]

x_test = test[features]
y_test = test["FTR"]

