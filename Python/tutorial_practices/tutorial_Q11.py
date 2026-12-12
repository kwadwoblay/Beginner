#importing Libraries
import numpy as np
import matplotlib.pyplot as plt 

time = np.arange(0,2*np.pi+1,np.pi/100)
y_function = np.sin(time)

plt.plot(time,y_function, label= 'y = sin(t)', linestyle = '--', lw = 2, color = 'black')
plt.xlabel('Radians')
plt.ylabel('Sine Function')
plt.title('Sine against Time')
plt.legend()
plt.grid(True,color= (0.9,0.4,0.2))
plt.show()
