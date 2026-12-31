import numpy as np
import pandas as pd

df = pd.read_csv('D:/Ai-Ml/Ml/04_Pandas_series/subs.csv')
df = df.squeeze()
kohli = pd.read_csv('D:/Ai-Ml/Ml/04_Pandas_series/kohli_ipl.csv',index_col='match_no')
kohli = kohli.squeeze()
movie = pd.read_csv('D:/Ai-Ml/Ml/04_Pandas_series/bollywood.csv',index_col='movie')
movie = movie.squeeze()
marks={
    'math':1007,
    'eng':57,
    'Science':97,
}
marks_series=pd.Series(marks)

#using indexing
# marks_series['math'] = 100
# print(marks_series)
# marks_series.iloc[1] = 100
# print(marks_series)

#using slicing
run_ser = pd.Series([12,23,48,96,102])
# print(run_ser)
# run_ser[2:4]=[100,100]
# print(run_ser)

#fancy indexing
# run_ser[[0,3,4]]=[0,0,0]
# print(run_ser)

