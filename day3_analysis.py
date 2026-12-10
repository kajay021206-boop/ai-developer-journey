import pandas as pd
import numpy as np

student={
    "Name":["Ajay","Ravi","Priya","Kiran","Sneha","Rahul"],
    "Branch":["CSE","ECE","CSE","AI","ECE","AI"],
    "Marks":[88,72,91,85,64,94],
    "Attendance":[92,78,95,88,70,96]
}

df=pd.DataFrame(student)
df.to_csv("student_data.csv",index=False)

loaded_df=pd.read_csv("student_data.csv")
print("Loaded CSV Data:\n",loaded_df)
loaded_df["Status"]=np.where(loaded_df["Marks"]>=75,"Distination","Pass")
print("\nWith Status Coiumn:\n",loaded_df)
branch_summary=loaded_df.groupby("Branch")[["Marks","Attendance"]].mean()
print("\nBranch-wise Average:\n",branch_summary)