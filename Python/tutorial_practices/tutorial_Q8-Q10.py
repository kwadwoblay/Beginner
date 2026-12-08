#importing libraries
import numpy as np
#import matplotlib.pyplot as plt

#Variables and basic arithmetic
print('Question 8')
voltage, current, resistance  = 230, 8, 15
power = voltage*current
resistance_cal = voltage/current
time = 6 #in hours
energy = power*time 

print(f'Power: {power} W\nResistance: {resistance_cal} \u03A9 \nEnergy: {energy} Wh')

#Vectors and element-wise operations
print('\nQuestion 8')
voltage = np.array([220, 225, 230, 235, 240])
current = np.array([4, 5, 6, 7, 8])
power = voltage*current 
avg_ = power.mean()
max_ = power.max()
min_ = power.min()

print(f'Power = {power} \nMaximun Power: {max_} \nMinimum Power: {min_} \nAverage Power: {avg_}')
