def progress_days(week):
    miles=0
    count=0
    for days in week:
        if days > miles:
            count +=1
            miles = days
        else:
            miles = days
    print('Number of progress days:')
    return count

week0=[10, 11, 12, 9, 10]
print(progress_days(week0))