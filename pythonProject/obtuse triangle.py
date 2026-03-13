import itertools
import math
def length(c1,c2):
    distance = math.sqrt((c1[0] - c2[0])**2 + (c1[1] - c2[1])**2)
    return round(distance,6)

def bases(coordintes):
    sides = []
    pairs = list(itertools.combinations(coordintes,2))
    for co in pairs:
        sides.append(length(co[0],co[1]))

    return sides


input_coordinates = []
while True:
    coord = input()
    if coord == "-1":
        break

    input_coordinates.append(tuple(map(int,coord.split())))

def angles(sides):
    a,b,c = sides[0],sides[1],sides[2]

    cosA = (b ** 2 + c ** 2 - a ** 2) / (2 * b * c)
    cosB = (a ** 2 + c ** 2 - b ** 2) / (2 * a * c)
    cosC = (a ** 2 + b ** 2 - c ** 2) / (2 * b * a)
    print(cosA,cosB,cosC)

    if cosA < 0 or cosB < 0 or cosC < 0:
        return True
    return False

triangle_coordinates = list(itertools.combinations(input_coordinates,3))

count = 0

for coord in triangle_coordinates:
    sides = bases(coord)
    print(sides)
    if angles(sides):
        count += 1

print(count)







