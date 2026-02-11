import pandas as pd

df = pd.read_csv("student.csv")

def band (grade):
    if grade <= 9:
        return"Low"
    elif grade <=14 :
        return "Medium"
    else:
        return "High"

df ["grade_band"] = df["grade"].apply(band)

summary = df.groupby("grade_band").agg(
    students= ("grade", "count"),
    avg_absences = ("absences","mean"),
    internet_percent = ("internet", "mean")
)
summary["internet_percent"] *= 100
summary = summary.reset_index()
summary.to_csv("student_bands.csv",index = False)

print(summary)


