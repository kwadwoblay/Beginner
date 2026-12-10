#IF_ELSE control 
load = input("Enter Transformer's load: ")

try:
    load = float(load)

    if load < 50:
        print('Light Load')
    elif load <= 80:
        print('Normal Load')
    else:
        print('Heavy Load')

except ValueError:
    print('Load has to be a number')


