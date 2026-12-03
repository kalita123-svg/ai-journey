import pandas as pd
from sklearn.model_selection import cross_val_predict, cross_val_score
from sklearn.metrics import confusion_matrix
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import precision_score, recall_score

url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/tips.csv"
df = pd.read_csv(url)

df["tip_pct"] = df["tip"] / df["total_bill"] * 100
df["generous"] = df["tip_pct"] >= 16
X = df[["total_bill", "size"]]
y = df["generous"]

scores = cross_val_score(LogisticRegression(), X, y, cv=5)
pred = cross_val_predict(LogisticRegression(), X, y, cv=5)
print(scores.mean())
print(confusion_matrix(y, pred))
print(precision_score(y, pred))
print(recall_score(y, pred))