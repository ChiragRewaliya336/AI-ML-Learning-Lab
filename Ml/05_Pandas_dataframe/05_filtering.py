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

#filtering

#find all final winner:
# new_df=ipl[ipl['MatchNumber']=='Final']
# print(ipl[ipl['MatchNumber']=='Final'][['Season','WinningTeam']])
# print(new_df[['Season','WinningTeam']])


#how many matches have super over :
# new_df = ipl[ipl['SuperOver']=='Y'][['Date','Team1','Team2','WinningTeam']]
# count = ipl[ipl['SuperOver']=='Y'][['Date','Team1','Team2','WinningTeam']].shape[0]
# print(new_df)
# print(count)


#how many matches csk won:
# new_df = ipl[(ipl['City']=='Kolkata') & (ipl['WinningTeam']=='Chennai Super Kings')][['Date','Team1','Team2','WinningTeam']]
# print(new_df)

#toss winner is match winner in percentage:
# new_df = ipl[ipl['TossWinner']==ipl['WinningTeam']][['Date','Team1','Team2','TossWinner','WinningTeam']]
# print(new_df)


#movie with rating higher than 8:
# new_df = movie[(movie['imdb_rating']>8) & (movie['imdb_votes']>10000)]
# print(new_df)


#action movies with rating higher than 8:
mask1 = movie['genres'].str.split('|').apply(lambda x: 'Action' in x)
# mask1 = movie['genres'].str.contains('Action')
mask2 = movie['imdb_rating']>8
print(movie[mask1 & mask2])