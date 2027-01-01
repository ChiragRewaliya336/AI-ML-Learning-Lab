import numpy as np
import pandas as pd

movie= pd.read_csv('D:/Ai-Ml/Ml/05_Pandas_dataframe/movies.csv')

# print(movie.shape)

# print(movie.dtypes)

# print(movie.index)

# print(movie.columns)

# print(movie.head())

# print(movie.tail())


# print(movie.sample())

# print(movie.info())
# print(movie.describe())
# print(movie.isnull().sum())

# print(movie.duplicated().sum())

student_data=[
    [100,80,10],
    [100,60,90],
    [10,90,1]
]
d = pd.DataFrame(student_data,columns=['iq','marks','age'])

d.rename(columns={'iq':'intelligence'},inplace=True)