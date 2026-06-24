import pandas as pd
import numpy as pd

data={
    "student_ID":[101,102,103,104,105],
    "Name":["Ritika","Aman","Priya","Rahul","Neha"],
    "course":["BCA","BCA","BCA","BCA","BCA"],
    "Marks":[96.78,39,58,80]
}

df=pd.DataFrame(data)
print(df)