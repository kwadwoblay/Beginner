#take user input 
print('Voltage Checker')
voltage = input('Enter Voltage: ')

try:
    voltage = float(voltage)

    if voltage >= 220 and voltage <= 240:
        print('Voltage acceptable')
    else:
        print('Voltage unacceptable')

except ValueError:
    print('Voltage as to be a Number')
