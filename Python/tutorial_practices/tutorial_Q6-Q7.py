#importing libries 
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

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
print('Question 7')
df = pd.DataFrame({
    'Days': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'],
    'Energy (kWh)': [120, 145, 138, 160, 175]
    })

avg_ = df['Energy (kWh)'].mean()
high = df['Energy (kWh)'].max()
low = df['Energy (kWh)'].min()
high_day = df['Energy (kWh)'].idxmax()
low_day = df['Energy (kWh)'].idxmin()

print(df)
print(f'Average daily energy is {avg_}')
print(f'Highest: {high} kWh on {df.loc[high_day, 'Days']}')
print(f'Lowest: {low} kWh on {df.loc[low_day, 'Days']}')


#plot 
plt.plot(df['Days'], df['Energy (kWh)'], marker = 'o')
plt.title("Daily Energy For The Week")
plt.xlabel('Days')
plt.ylabel('Energy (kWh)')
plt.grid()
plt.savefig("Python/graph_images/tutorialQuestion7Chart.png")
plt.show()
