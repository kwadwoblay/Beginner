#inporting libries 
import pandas as pd
import numpy as np

#Nested IF classification
print('Question 6')

df = pd.DataFrame({
    'feeder loads': [25,45,65,85,105]
    })

conditions = [df['feeder loads'] < 40,df['feeder loads'] > 70]
choices = ['LOW','HIGH']

df['Classification'] = np.select(conditions,choices,default='MEDIUM')

print(df)

#Spreadsheet charting
Print('Question 5')

df = pd.DataFrame({
    'Days': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'],
    'Energy (kWh)': [120, 145, 138, 160, 175]
    })

avg_ = mean(df['Energy (kWh)'])

print(df)
print(f'Average daily energy is {avg_}')

