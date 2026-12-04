full_dot = '● '
empty_dot = '○ '

def character_check(info):
    
    if not isinstance(info,dict):
        return 'info must be a dict'

    if 'Name' not in info or not isinstance(info['Name'],str) or info['Name'].strip() == '' or ' ' in info['Name']:
        return f'Error; \n-Enter a name \n-It have to be a string \n-There should be no space'
    
    if 'STR' not in info or not isinstance(info['STR'],int) or info['STR'] < 1 or info['STR'] > 5:
        return f'Error; \n-Enter your strenght \n-It should be an integer \n-It should be more than 1 \n-It should be less than 5'

    if 'INT' not in info or not isinstance(info['INT'],int) or info['INT'] < 1 or info['INT'] > 5:
        return f'Error; \n-Enter your Intellitence \n-It should be an integer \n-It should be more than 1 \n-It should be less than 5'

    if 'CHA' not in info or not isinstance(info['CHA'],int) or info['CHA'] < 1 or info['CHA'] > 5:
        return f'Error; \n-Enter your Chamaic \n-It should be an integer \n-It should be more than 1 \n-It should be less than 5'

    if info['STR'] + info['INT'] + info['CHA'] < 5:
        return 'Error \n-have to start a level 5'

    name = info['Name']
    str_ = info['STR']
    int_ = info['INT']
    cha_ = info['CHA']

    return f'{name}\nSTR {str_ * full_dot}{(10 - str_) * empty_dot}\nINT {int_ * full_dot}{(10 - int_) * empty_dot}\nCHA {cha_ * full_dot}{(10 - cha_) * empty_dot}'



