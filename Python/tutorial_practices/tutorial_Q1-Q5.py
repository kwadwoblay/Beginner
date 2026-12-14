import pandas as pd
import numpy as np
print('Question 1')
#table
data = {
        'Load': ['L1', 'L2', 'L3', 'L4'],
        'Voltage(V)': [230, 225, 240, 218 ],
        'Current(A)': [5, 8, 6, 10 ]
        }

table = pd.DataFrame(data)

table['S(VA)'] = table['Voltage(V)']*table['Current(A)']
max_ = table['S(VA)'].max()
min_ = table['S(VA)'].min()
avg_ = table['S(VA)'].mean()
sum_ = table['S(VA)'].sum()
print(table)
print(f'Sum = {sum_}, Average = {avg_}, Minimum = {min_}, Maximum = {max_}')


print('Question 2')
current = 4

df = pd.DataFrame({
    'Resistance': [10,15,20,25,30]
    })
df['Voltage(V)'] = df['Resistance']*current

print(df)

print('When current is 6A')

current_2 = 6
df = pd.DataFrame({
    'Resistance': [10,15,20,25,30]
    })
df['Voltage(V)'] = df['Resistance']*current_2


print(df)

print('Question 3')
df = pd.DataFrame({
    'Voltage(V)': [228,242,215,235,250]
    })
df['Status'] = np.where(df['Voltage(V)'].between(220,240), 'Acceptable'.upper(),'Unacceptable'.upper())

print(df)

#Excel IF with AND
print('Question 4')

df = pd.DataFrame({
    'Voltage(V)': [230,220,240,245,230,215],
    'Current(A)': [8,10,10,5,12,9]
    })

df['Result'] = np.where((df['Voltage(V)'].between(220,240)) & (df['Current(A)'] <= 10), 'OPERATE','DO NOT OPERATE')

print(df)

#Excel IF with OR
print('Question 5')

df = pd.DataFrame({
    'Transformer': ['T1','T2','T3','T4'],
    'Loading(%)' : [75,92,80,95],
    'Temperature(\u00B0C)': [65,70,85,88]
    })

df['Status'] = np.where((df['Loading(%)'] > 90) | (df['Temperature(\u00B0C)'] > 80), 'ALARM', 'NORMAL')

print(df)
