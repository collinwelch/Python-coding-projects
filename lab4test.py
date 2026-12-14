if (fruit1 == fruit2) and (fruit2 == fruit3):
    isAWin = True 
else: 
    if (fruit1 == fruit2) and (fruit3 == 'Wild') or (fruit1 == 'Wild') and (fruit2 == fruit3) or (fruit1 == fruit3) and (fruit2 == 'Wild'):
        isAWin = True
    else:
        if (fruit1 == 'Wild') and (fruit2 == 'Wild') or (fruit2 == 'Wild') and (fruit3 == 'Wild') or (fruit1 == 'Wild') and (fruit3 == 'Wild'):
            isAWin = True 
        else: 
            isAWin = False
