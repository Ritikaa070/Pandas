
import  pandas as pd
import numpy as np


data = {
    'Name' : ['gwen' , 'ben', 'kevin', 'nan', 'ivy'],
    'Age'  : [25, np.nan, 30, 28, np.nan],
    'Salary': [50000, 60000, np.nan, 55000, 70000]
}

df = pd.DataFrame(data)
print(df)
