import numpy as np
import pandas as pd
movie= pd.read_csv('D:/Ai-Ml/Ml/05_Pandas_dataframe/movies.csv')
ipl= pd.read_csv('D:/Ai-Ml/Ml/05_Pandas_dataframe/ipl-matches.csv')
student_data=[
    [100,80,10],
    [100,60,90],
    [10,90,1]
]
d = pd.DataFrame(student_data,columns=['iq','marks','age'])
student_dict ={
    'name':['Chirag','Rohit','Ramesh'],
    'id':[100,101,102],
    'marks':[80,60,90],
    'age':[10,90,1]
}
d2 = pd.DataFrame(student_dict)

# movie['Country'] ='India'
# print(movie.head(10))

# #form existing ones:
# movie.dropna(inplace=True)
# movie['Lead actor']=movie['actors'].str.split('|').apply(lambda x: x[0])
# print(movie.head(10))


#info:
print(movie.info())


ipl['ID']= ipl['ID'].astype('int32')
print(ipl.info())