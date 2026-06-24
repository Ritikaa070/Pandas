import pandas as pd

data = {
    "Emp_ID":[1,2,3,4,5],
    "Name":["Ritika","Aman","Priya","Rahul","Neha"],
    "Department":["HR","IT","HR","Finance","IT"],
    "Salary":[60000,45000,55000,70000,50000]
}

df = pd.DataFrame(data)

# Salary descending order
sorted_df = df.sort_values(by="Salary", ascending=False)

print("Sorted Employees:")
print(sorted_df)

# Top 3 employees
print("\nTop 3 Employees:")
print(sorted_df.head(3))