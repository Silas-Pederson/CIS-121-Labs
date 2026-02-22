def last_letters(input_sentence):
    letters=''
    input_sentence+=' '
    #how can we interate thru each char in sentence:
    for i in range(len(input_sentence)-1):
    #check char w/ next
        if input_sentence[i+1] == ' ':
            letters+= input_sentence[i]
    #if next char is space then current char is in the output
    return letters
sentence='wingardium leviosa makes objects float'
print(last_letters(sentence))

