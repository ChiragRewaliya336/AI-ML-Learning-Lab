import numpy as np
import pandas as pd
movie= pd.read_csv('D:/Ai-Ml/Ml/05_Pandas_dataframe/movies.csv')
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
d2.set_index('name',inplace=True)
# print(movie)
#single column selection:series
# print(movie['title_x'])
# print(type(movie['title_x']))

# #multiple column selection: dataframe
# print(movie[['title_x','year_of_release','actors']])


#row selection:
print(d2)
print(d2.iloc[0]) #first row
print(d2.iloc[0:2]) #first two rows


#fancy indexing
print(d2.iloc[[0,2]]) #first and third row

# #using label:
# print(d2.loc['Chirag']) #first row
# print(d2.loc['Chirag':'Ramesh']) #first to third row last row included
# print(d2.loc[['Chirag']]) #first row as DataFrame


#fetching specific rows and columns:
print(movie.iloc[0:2,0:3]) #first two rows and first three columns
print(movie.loc[0:2,'title_x':'year_of_release']) #first two rows and first three columns