def lag_days(runs):
    miles=0
    count=0
    for day in runs:
        if day<miles:
            count+=1
            miles=day
        else:
            miles=day
    print('Number of lag days:')
    return count

run_record=[10,11,12,9,10]
print(lag_days(run_record))

run_record_1=[6,5,4,3,2,9]
print(lag_days(run_record_1))