import character_check as cc

#Taking Varible from User

name = input('Name: ')
str_ = input('STR: ')
int_ = input('INT: ')
cha_ = input('CHA: ')

try: 
    str_ = int(str_)
    int_ = int(int_)
    cha_ = cha_(cha_)
except ValueError as e:
    print(f'Error: {e}:')


info = dict(Name = name, STR = str_, INT = int_, CHA = cha_) 
info =  cc.character_check(info)
print(info)
