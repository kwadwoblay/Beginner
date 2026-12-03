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

print('Question 3')
df = pd.DataFrame({
    'Voltage(V)': [228,242,215,235,250]
    })
df['Status'] = np.where(df['Voltage(V)'].between(220,240), 'Acceptable'.upper(),'Unacceptable'.upper())

print(df)
