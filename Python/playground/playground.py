import character_check as cc

#Taking Varible from User
name = input('Name: ')
str_ = input('STR: ')
int_ = input('INT: ')
cha_ = input('CHA: ')

#Checking if Varibles are vailed
while True:
    if not isinstance(str_,int):
        print('STR have to be an integer')
    
    elif not isinstance(int_,int):
         print('INT have to be an integer')

    elif not isinstance(cha_,int):
        print('CHA  have to be an integer')
    else:
        pass 

str_ = int(str_)
int_ = int(int_)
cha_ = int(cha_)

info = dict(Name = name, STR = str_, INT = int_, CHA = cha_) 
info =  cc.character_check(info)
print(info)
