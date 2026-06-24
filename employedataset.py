

import pandas as pd

data = {
    "Emp_ID":[1,2,3,4,5],
    "Name":["Ritika","Aman","Priya","Rahul","Neha"],
    "Department":["HR","IT","HR","Finance","IT"],
    "Salary":[60000,45000,55000,70000,50000]
}

df = pd.DataFrame(data)

print("Employee Dataset")
print(df)

# Employees earning above 50000
print("\nEmployees earning above 50000:")
print(df[df["Salary"] > 50000])

# HR Employees
print("\nHR Employees:")
print(df[df["Department"] == "HR"])

# Highest Salary Employee
print("\nHighest Salary Employee:")
print(df[df["Salary"] == df["Salary"].max()])