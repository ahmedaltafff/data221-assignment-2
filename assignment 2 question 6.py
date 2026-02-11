import pandas as pd
df = pd.read_csv("crime.csv")

def grouped (x):
  if x >= 0.5:
    return "HighCrime"
  else:
     return "LowCrime"
df["risk"] = df["ViolentCrimesPerPop"].apply(grouped)
avg = df.groupby("risk")["PctUnemployed"].mean()

print("HighCrime:", avg["HighCrime"])
print("LowCrime:",avg["LowCrime"])







