larger=int(input('Enter the larger number: '))
smaller=int(input('Enter the smaller number: '))
count=0
while larger > smaller :
    larger = larger / 2
    count += 1
print(count-1)