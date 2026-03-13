# Quadriic equation roots

# defining a function
try:
    def root(a, b, c):
        delta = ((b ** 2) - (4 * a * c))
        if delta > 0:
            x_1 = -(b / (2 * a)) + (delta ** 0.5) / (2 * a)
            x_2 = -(b / (2 * a)) - (delta ** 0.5) / (2 * a)
            if x_1 > x_2:
                return f"{x_1:.2f}", f"{x_2:.2f}"
            else:
                return f"{x_2:.2f}", f"{x_1:.2f}"
        elif delta == 0:
            x = -(b / (2 * a))
            return f"{x:.2f}", f"{x:.2f}"
        else:
            real = -b / (2 * a)
            img = ((-delta) ** 0.5) / (2 * a)
            x = complex(real,img)
            return f"{x.real:.2f}+{x.imag:.2f}i", f"{x.real:.2f}-{x.imag:.2f}i"


    [a,b,c] = map(int, input().split())

    x_1, x_2 = root(a, b, c)
    print(x_1, x_2)


except Exception as e:
    print(e)






