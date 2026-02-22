def reverse_string(word):
    rString=''
    for letter in word:
        rString = letter + rString
    return rString
print(reverse_string('hello'))