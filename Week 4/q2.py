userWord=input('Enter your word: ').replace(' ','')
output=''
for position in range(1, len(userWord),2):
    output += userWord[position]
print(output)