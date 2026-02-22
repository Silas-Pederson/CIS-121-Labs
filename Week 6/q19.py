def is_acronym(acronym,words):
    #make the acronym string and turn it into a list
    acro=[]
    for ch in acronym:
        acro.append(ch)
    #take the first letter in each word of the list and store it
    seen=[]
    for letter in words:
        seen.append(letter[0])
    
    print(acro,seen)

    #compare the two lists
    if acro==seen:
        return True
    else:
        return False

lyst=['professional','golf','association']
acc='pga'
print(is_acronym(acc,lyst))

lyst1=['national','football','league']
acc1='nf'
print(is_acronym(acc1,lyst1))