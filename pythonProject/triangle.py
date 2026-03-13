def length(c_1, c_2):
    l = (c_1[1] - c_2[1]) ** 2 + (c_1[0] - c_2[0]) ** 2
    return l


def check_valid(l_1, l_2, l_3):
    if l_1 ** 0.5 < l_2 ** 0.5 + l_3 ** 0.5 and l_2 ** 0.5 < l_2 ** 0.5 + l_1 ** 0.5 and l_3 ** 0.5 < l_2 ** 0.5 + l_1 ** 0.5:
        return True
    else:
        return False


def classify_triangle(points):
    c_1, c_2, c_3 = points[0], points[1], points[2]
    l_1, l_2, l_3 = length(c_1, c_2), length(c_2, c_3), length(c_1, c_3)
    if check_valid(l_1, l_2, l_3):
        if l_1 == l_2 + l_3 or l_2 == l_1 + l_3 or l_3 == l_2 + l_1:
            return "Right Angled"
        elif l_1 < l_2 + l_3 and l_2 < l_1 + l_3 and l_3 < l_2 + l_1:
            return "Acute"
        else:
            return "Obtuse"
    else:
        return "Invalid"


points = eval(input())
print(classify_triangle(points))
