def first_letters(sentence):
    wordLyst=[]
    foundword=''
    letters=''
    for i in sentence:
        if i==' ' or i=='.':
            wordLyst.append(foundword)
            letters+=wordLyst[0][0]
            wordLyst=[]
            foundword=''
            #letters += foundword[0]
        else:
            foundword+=i
    return letters
print(first_letters('I love pizza.'))