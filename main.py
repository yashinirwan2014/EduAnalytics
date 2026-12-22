import pandas as pd
import matplotlib.pyplot as plt

subjects = ["Physics", "Chemistry", "Mathematics", "English", "IP"]

data = pd.read_csv("data/marks.csv")

data["Total"] = data[subjects].sum(axis=1)
data["Percentage"] = data["Total"] / len(subjects)

print("STUDENT MARKS")
print(data[["student"] + subjects + ["Total", "Percentage"]])

print("\nAVERAGE MARKS")
print(data[subjects].mean())

data.to_csv("class_report.csv", index=False)

average = data[subjects].mean()
plt.bar(subjects, average)
plt.title("Average Marks in Each Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.show()

print("\nReport saved in class_report.csv")
