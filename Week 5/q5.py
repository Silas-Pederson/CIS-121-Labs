def is_isogram(word):
    seen=[]
    for letter in word:
        if letter in seen:
            return False
        seen.append(letter)
    return True

inp='newletter'
inp2='sigma'
print(is_isogram(inp))
print(is_isogram(inp2))