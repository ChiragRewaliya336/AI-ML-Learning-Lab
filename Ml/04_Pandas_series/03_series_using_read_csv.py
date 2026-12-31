import numpy as np
import pandas as pd

# df = pd.read_csv('D:/Ai-Ml/Ml/04_Pandas_series/subs.csv')
# df = df.squeeze()
# print(type(df))
# print(df)


# kohli = pd.read_csv('D:/Ai-Ml/Ml/04_Pandas_series/kohli_ipl.csv',index_col='match_no')
# kohli = kohli.squeeze()
# print(type(kohli))
# print(kohli)


movie = pd.read_csv('D:/Ai-Ml/Ml/04_Pandas_series/bollywood.csv',index_col='movie')
movie = movie.squeeze()
print(type(movie))
print(movie)


# movie = pd.read_csv('D:/Ai-Ml/Ml/04_Pandas_series/bollywood.csv',index_col='movie')
# print(type(movie))
# print(movie)