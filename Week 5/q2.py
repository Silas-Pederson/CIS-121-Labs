def body_temp(temp):
    letter=temp[-1]
    value=float(temp[0:-1])
    if letter == 'C':
        if value > 37:
            return True
        else:
            return False
    if letter == 'F':
        if value > 98.6:
            return True
        else:
            return False
        
print(body_temp('99F'))