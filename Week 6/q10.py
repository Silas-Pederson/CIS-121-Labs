def largest_even(number_list):
    final=0
    for number in number_list:
        if number % 2 ==0:
            if number > final:
                final=number
    print(f'Largest even number in {number_list}.')
    return final

lyst=[1,4,18,19,24,19,22,44,28,7,29]
print(largest_even(lyst))

lyst0=[5,3,1,7,6,8,2]
print(largest_even(lyst0))