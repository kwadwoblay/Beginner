#Custom function:

def electrical_power(voltage,current):
    power = voltage * current 
    resistance = voltage/current 
    return power , resistance 

#f'Power: {power} unit \nResistance: {resistance} \u03A9'


power, resistance = electrical_power(230,5)
power1, resistance1 = electrical_power(240,8)
power2, resistance2 = electrical_power(220,10)


print(f'Power = {power} W, Resistance = {resistance} \u03A9')
print(f'Power = {power1} W, Resistance = {resistance1} \u03A9')
print(f'Power = {power2} W, Resistance = {resistance2} \u03A9')
