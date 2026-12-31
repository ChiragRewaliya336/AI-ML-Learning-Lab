import numpy as np
import pandas as pd

#string
country =['India','Nepal','Pakistan','SriLanka']
c=pd.Series(country)
print(c)


#interger
runs=[100,24,56,100,264]
d = pd.Series(runs,dtype=np.int32)
print(d)


#custom index
marks=[67,39,100,97]
sub=['Eng','Hindi','Math','Science']
a= pd.Series(marks,index=sub)
print(a)


#setting a name
a= pd.Series(marks,index=sub,name='Chirag Marks')
print(a)


#dict:
marks={
    'math':1007,
    'eng':57,
    'Science':97,
}

marks_series=pd.Series(marks)
print(marks_series)