import math
#importing math module
radius=5
#this means to square something
example=5**2
#pi r ^2
areaOfCircle=math.pi*(radius**2)
print(areaOfCircle)
#volume
#4/3 pi r cubed
volumeOfSphere=(4/3)*math.pi*(radius**3)
print(volumeOfSphere)

print(f'if the radius is {radius}...\nthen the area must me {round(areaOfCircle)} \nand the volume must be {round(volumeOfSphere)}')