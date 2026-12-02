import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.model_selection import cross_val_score
from sklearn.linear_model import LinearRegression

url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/tips.csv"
df = pd.read_csv(url)
y = df["tip"]
feature_sets = {
    "bill only": df[["total_bill"]],
    "bill + size": df[["total_bill", "size"]],
    "bill + smoker": pd.get_dummies(df[["total_bill", "smoker"]], columns=["smoker"], drop_first=True),
}

for name, X in feature_sets.items():
    scores = cross_val_score(LinearRegression(), X, y, cv=5)
    print(f"{name}: {scores.mean():.3f}")
y = df["tip"]
#X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

#model = LinearRegression()
#model.fit(X_train, y_train) 
#print(model.score(X_test, y_test))   
#print(model.predict(pd.DataFrame({"total_bill": [40], "smoker_Yes": [1]})))
#print(model.coef_)       
#print(model.intercept_)