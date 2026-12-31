import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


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

# plt.plot(df)
# plt.show()

e = movie.value_counts().head(20)
e.plot(kind='bar')
plt.show()
