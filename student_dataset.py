import pandas as pd

data={
"student_ID":[101,102,103,104,105],
"Name":["Ritika","Aman","Priya","Rahul","Neha"],
"course":["BCA","BCA","BCA","BCA","BCA"],
"Marks":[96.78,39,58,85]
}
df=pd.DataFrame(data)
print(df)

print("\n student above marks 80: ")
print(df[df["Marks"]>80])
print("\n student above marks 80: ")
print(df[df["Marks"]>80])
print("\n Topper:")
topper=df[df["Marks"]==df["Marks"].max()]
print(topper)