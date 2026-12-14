#importing libraries
import numpy as np
#import matplotlib.pyplot as plt

#Variables and basic arithmetic
print('Question 8')
voltage, current, resistance  = 230, 8, 15
power = voltage*current/1000
resistance_cal = voltage/current
time = 6 #in hours
energy = power*time 

print(f'Power: {power} kW\nResistance: {resistance_cal} \u03A9 \nEnergy: {energy:.02f} kWh')

#Vectors and element-wise operations
print('\nQuestion 9')
voltage = np.array([220, 225, 230, 235, 240])
current = np.array([4, 5, 6, 7, 8])
power = voltage*current 
avg_ = power.mean()
max_ = power.max()
min_ = power.min()

print(f'Power = {power} \nMaximum Power: {max_} \nMinimum Power: {min_} \nAverage Power: {avg_}')

#Matrix creation and indexing:
print('\nQuestion 10')

A = np.array([[12, 15, 18, 20],
             [22, 25, 28, 30],
             [32, 35, 38, 40],
             [42, 45, 48, 50]])
print(A)
print(f'(a) the third column; {A[:,2]}\n')
print(f'(b) the second row; {A[1,:]}\n')
print(f'(c) rows 2 to 4; {A[1:4,:]}\n')
print(f'(d) columns 2 to 4; {A[:,1:4]}\n')
print(f'(e) the element in row 3, column 2; {A[2,1]}\n')

