import matplotlib.pyplot as plt
import pandas as pd

data = {
    "User":  ["Thor","Hulk","IronMan","CaptainAmerica","Deadpool","Hawkeye","BlackWidow","Daredevil"],
    "Risk":  ["CRITICAL","CRITICAL","HIGH","MEDIUM","SAFE","CRITICAL","HIGH","SAFE"],
    "Score": [0, 0, 2, 5, 8, 0, 2, 9]
}

df = pd.DataFrame(data)
colors = {"CRITICAL":"#d62728","HIGH":"#ff7f0e","MEDIUM":"#ffdd57","LOW":"#2ca02c","SAFE":"#1f77b4"}
bar_colors = [colors[r] for r in df["Risk"]]

plt.figure(figsize=(10, 5))
plt.bar(df["User"], df["Score"], color=bar_colors)
plt.title("Password Risk Scores by User")
plt.xlabel("User")
plt.ylabel("Score (0–9)")
plt.ylim(0, 10)
plt.tight_layout()
plt.savefig("risk_chart.png")
plt.show()