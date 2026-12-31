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


#len/type/dir/sorted/amx/min
print(len(df))
print(type(df))
print(max(df))
print(min(df))
# print(sorted(df))
# print(dir(df))


#type conversion
a=list(marks_series)
print(a)

#membership:
# print(movie)
print('Company (film)' in movie)
print('Company (film)' in movie.values)

# for i in movie:
#     print(i)

# for i in movie.index:
#     print(i)

#operator
#arithmetic operator
print(100-marks_series)

#relational operator
# print(kohli[kohli>=50])


#Boolean indxing
print(kohli[kohli>=50])
print(kohli[kohli>=50].size)
print(kohli[kohli==0].size)
num=movie.value_counts()
print(num[num>20])