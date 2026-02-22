#In Harry Potter, the currency consists of knuts, sickle, and galleon. There are 29 knuts in one sickle
#and 17 sickles in one galleon. Write a program that will convert some amount of knuts into the fewest
#amount of coins possible.

wallet = int(input('How many knuts do you have: '))
# 993 / 493 = 2 gallons FLOOR DIVISION
galleons =  wallet // 493 
# 993 - (493 * 2) = 7 knuts 
knuts_remaining = wallet - (galleons * 493)

# Sickle
sickle =  knuts_remaining // 17 
knuts_remaining = knuts_remaining - (sickle * 17)


# Knuts
if knuts_remaining>0:
    knuts=knuts_remaining


output = ""
if galleons != 0:
    output += f"Galleons : {galleons} "
if sickle != 0:
    output += f"sickle : {sickle} "
if knuts != 0:
    output += f"knuts : {knuts}"

print(output)


