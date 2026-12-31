import numpy as np
import pandas as pd
marks={
    'math':107,
    'eng':57,
    'Science':97,
}

marks_series=pd.Series(marks,name='Chirag Marks')
print(marks_series.size)
print(marks_series.dtype)
print(marks_series.name)
print(marks_series.is_unique)
print(marks_series.index)
print(marks_series.values) #numpy array 

