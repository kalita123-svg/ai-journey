import pandas as pd
import matplotlib.pyplot as plt

url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/tips.csv"
df = pd.read_csv(url)
df["tip_pct"] = (df["tip"] / df["total_bill"] * 100).round(2)
by_day = df.groupby("day")["tip_pct"].mean().round(2)
#print(by_day)
#print(by_day.idxmax())
#print(by_day.max())
summary = df.groupby("day")["tip_pct"].agg(["mean", "count"]).round(2)
summary = summary.reindex(["Thur", "Fri", "Sat", "Sun"])
print(summary)
plt.bar(summary.index, summary["mean"])
plt.xlabel("Day")
plt.ylabel("Mean Tip Percentage")
plt.title("Tip Percentage by Day")
plt.savefig("tips_by_day.png")
plt.show()
