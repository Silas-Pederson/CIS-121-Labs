def skip_letter(word):
    word_list=[]
    for letter in word:
        word_list.append(letter)
    output=[]
    index=0
    for i in word_list:
        if index % 2 == 0:
            output.append(i)
        index+=1
    return output

word0='counterattack'
print(skip_letter(word0))

word1='because'
print(skip_letter(word1))