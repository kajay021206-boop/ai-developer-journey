import pandas as pd
import numpy as  np

data ={
    "Name":["Ajay","Ravi","Priya","Kiran","Sneha"],
    "Marks":[88,76,np.nan,92,85],
    "Attendance":[90,82,88,95,np.nan]
}

df=pd.DataFrame(data)
print("Full DataFrame:\n",df)
print("\nSummary Stats:\n",df.describe())

print("\nMissing values count:\n",df.isnull().sum())
df["Marks"]=df["Marks"].fillna(df["Marks"].mean())
df["Attendance"]=df["Attendance"].fillna(df["Attendance"].mean())
print("\nCleaned DataFrame:\n",df)

top_students=df[df["Marks"]>85]
print("\nTop Students (Marks>85):\n",top_students)
