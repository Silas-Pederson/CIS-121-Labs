num=int(input('Enter your number: '))
factor=1
while factor < num+1:
    if num % factor == 0:
        print(factor)
        factor+=1
    else:
        factor+=1