import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv("student_data.csv")
plt.bar(df["Name"],df["Marks"],color="skyblue",edgecolor="black")
plt.title("student marks comparison")
plt.xlabel("student Name")
plt.ylim(0,100)
plt.show()

plt.figure(figsize=(8,5))
plt.scatter(df["Attendance"],df["Marks"],color="green",s=100)
plt.title("Attendance vs marks correlation")
plt.xlabel("Attendance (%)")
plt.ylabel("Marks")
plt.grid(True)
plt.savefig("Attendance_vs_marks.png")
plt.show()