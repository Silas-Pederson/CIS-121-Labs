def boiling_temp(temp):
    letter=temp[-1]
    value=float(temp[0:-1])
    if letter == 'C':
        if value > 100:
            return True
        else:
            return False
    if letter == 'F':
        if value > 212:
            return True
        else:
            return False
        
print(boiling_temp('99F'))