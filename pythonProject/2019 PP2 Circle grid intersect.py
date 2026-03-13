import math

def distance(centre,i,j):
    x_0,y_0 = centre[0],centre[1]
    x_1,y_1 = j,i

    return math.sqrt((x_1-x_0)**2 + (y_1-y_0)**2)

def calculate_intersects(centre,width,height,radius):
    count = 0
    for i in range(height):
        for j in range(width):
            if distance(centre,i+0.5,j+0.5) < radius:
                count += 1
    return count


width,height = map(int,input().split())
circle_data = list(map(int,input().split()))
radius = circle_data[2]
centre = (circle_data[0],circle_data[1])
print(calculate_intersects(centre,width,height,radius))