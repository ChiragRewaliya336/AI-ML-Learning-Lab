import numpy as np
import pandas as pd

#using lsit 
student_data=[
    [100,80,10],
    [100,60,90],
    [10,90,1]
]
d = pd.DataFrame(student_data,columns=['iq','marks','age'])
print(d)

student_dict ={
    'id':[100,101,102],
    'marks':[80,60,90],
    'age':[10,90,1]
}
d2 = pd.DataFrame(student_dict)
print(d2)

e= pd.read_csv('D:/Ai-Ml/Ml/05_Pandas_dataframe/movies.csv')
print(e)