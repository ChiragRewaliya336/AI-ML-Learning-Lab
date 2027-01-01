import numpy as np
import pandas as pd
movie= pd.read_csv('D:/Ai-Ml/Ml/05_Pandas_dataframe/movies.csv')
student_data=[
    [100,80,10],
    [100,60,90],
    [10,90,1]
]
d = pd.DataFrame(student_data,columns=['iq','marks','age'])

#sum: automatic sum of all columns
print(d.sum())
print(d.sum(axis=1)) #sum of rows
print(d.mean(axis=1)) #mean of rows
print(d.mean(axis=0)) #mean of columns
print(d.median(axis=0)) #median of columns
print(d.median(axis=1)) #median of rows
