#Custom function:

def electrical_power(voltage,current):
    power = voltage * current 
    resistance = voltage/current 
    return f'Power: {power} unit \nResistance: {resistance} \u03A9'


print(electrical_power(230,5))
print(electrical_power(240,8))
print(electrical_power(220,10))
