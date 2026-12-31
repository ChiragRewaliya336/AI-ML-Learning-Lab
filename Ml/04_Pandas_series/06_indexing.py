import numpy as np
import pandas as pd

x= pd.Series([12,33,4,35,91,76,38,83,87,87])
movie = pd.read_csv('D:/Ai-Ml/Ml/04_Pandas_series/bollywood.csv',index_col='movie')
movie = movie.squeeze()
df = pd.read_csv('D:/Ai-Ml/Ml/04_Pandas_series/subs.csv')
df = df.squeeze()
kohli = pd.read_csv('D:/Ai-Ml/Ml/04_Pandas_series/kohli_ipl.csv',index_col='match_no')
kohli = kohli.squeeze()

#-ve indexing 
# print(x[0])
# print(x[1])
# # print(x[-1]) throw an error 
# print(movie)
# print(movie['Uri: The Surgical Strike'])


#slicing
print(kohli[5:16])


#fancy indexing
print(kohli[[1,3,4,5]])

#label indexing
print(movie['Uri: The Surgical Strike'])
