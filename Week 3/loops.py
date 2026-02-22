'''
number=1
total=0
while number<=6:
    if number % 2 == 0:
        number+=1
    else:
        total+=number
        number+=1
print(f'total={total}')
'''
for number in range(5,100):
    if number % 2 ==0:
        print(number)