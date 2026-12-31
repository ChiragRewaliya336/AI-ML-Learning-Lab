import numpy as np
import pandas as pd

df = pd.read_csv('D:/Ai-Ml/Ml/04_Pandas_series/subs.csv')
df = df.squeeze()
kohli = pd.read_csv('D:/Ai-Ml/Ml/04_Pandas_series/kohli_ipl.csv',index_col='match_no')
kohli = kohli.squeeze()
movie = pd.read_csv('D:/Ai-Ml/Ml/04_Pandas_series/bollywood.csv',index_col='movie')
movie = movie.squeeze()


#head and tail 
# print(df.head())
# print(kohli.head(3))


# print(movie.tail())
# print(kohli.tail(10))


#sample
# print(movie.sample())


#value_counts:
# print(movie)
# print(movie.value_counts())


#sorting_vlaue
# print(kohli.sort_values(ascending=False))
# print(kohli.sort_values(ascending=False).head(1).values[0])
# print(kohli)


#inplace: change in the original series
# print(kohli.sort_values(inplace=True))
# print(kohli)


#sort_index:
# print(movie)
# print(movie.sort_index())

