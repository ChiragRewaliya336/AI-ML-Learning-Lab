import numpy as np
import pandas as pd

df = pd.read_csv('D:/Ai-Ml/Ml/04_Pandas_series/subs.csv')
df = df.squeeze()
kohli = pd.read_csv('D:/Ai-Ml/Ml/04_Pandas_series/kohli_ipl.csv',index_col='match_no')
kohli = kohli.squeeze()
movie = pd.read_csv('D:/Ai-Ml/Ml/04_Pandas_series/bollywood.csv',index_col='movie')
movie = movie.squeeze()

#count:not count missing value
print(kohli.count())


#sum and prod:
print(df.sum())
print(df.prod())

#mean
print(df.mean())

#mdeian
print(kohli.median())


#mode: that value comes more time
print(movie.mode())


#std:
print(df.std())


#min/max
print(df.max())
print(df.min())


#describe
print(kohli.describe())