#take user input 
print('Voltage Checker')
voltage = input('Enter Voltage: ')

try:
    voltage = float(voltage)

    if 220 <= voltage <= 240:
        print('Voltage acceptable')
    else:
        print('Voltage unacceptable')

except ValueError:
    print('Voltage has to be a Number')
