import math

a = float(input())
b = float(input())
c = float(input())
if a == 0:
    print(-c/b)

else:
    discriminant = b**2 - 4*a*c

    if discriminant > 0:
        root_1 = (-b + math.sqrt(discriminant)) / (2*a)
        root_2 = (-b - math.sqrt(discriminant)) / (2*a)

    elif discriminant == 0:
        root_1 = root_2 = -b/(2*a)

    else:
        real = -b/(2*a)
        imaginary = (math.sqrt(-discriminant)) / (2*a)

        root_1 = complex(real, imaginary)
        root_2 = complex(real, -imaginary)

    print(root_1)
    print(root_2)