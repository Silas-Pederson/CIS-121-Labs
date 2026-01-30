myVar=int(input('Input Variable: '))
if myVar % 2 == 1:
    if myVar ** 3 != 27:
        myVar+=4
    else:
        myVar /= 1.5
else:
    if myVar <= 10:
        myVar *= 2
    else:
        myVar-= 2
print(myVar)

# A)
    #Assignment 1: 5
    #Assignment 2: 3
    #Assignment 3: 2
    #Assignment 4: 12

# B)
    #Assignment 1: Any odd number that is NOT 3
    #Assignment 2: Can only be 3
    #Assingment 3: Any even number up to ten
    #Assignment 4: Any even number past 10, but cannot include 10
