#importing Libraries
import numpy as np
import matplotlib.pyplot as plt 

time = np.linspace(0,2*np.pi,201)
y_function = np.sin(time)
#print(len(time))
#print(time[-1])

plt.plot(time,y_function, label= 'y = sin(t)', linestyle = '--', lw = 2, color = 'black')
plt.xlabel('Radians')
plt.ylabel('Sine Function')
plt.title('y = sin(t)')
plt.legend()
plt.grid(True,color= (0.9,0.4,0.2))
plt.show()
