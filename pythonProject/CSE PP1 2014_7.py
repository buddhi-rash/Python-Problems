def binary(num):
    bin = ""
    while num > 0:
        bin = str(num % 2) + bin
        num //= 2
    return bin

def distance(bin1,bin2):
    if len(bin1) > len(bin2):
        bin2 = "0"*(len(bin1)-len(bin2)) + bin2
    if len(bin1) < len(bin2):
        bin1 = "0"*(len(bin2)-len(bin1)) + bin1

    dis = 0

    for i in range(len(bin1)):
        if bin1[i] != bin2[i]:
            dis += 1
    return dis


m, n, p = map(int, input().split())

fixed_p = binary(p)

distance_list = []

for j in range(m, n+1):
    distance_list.append(distance(binary(j), fixed_p))

distance_list.remove(0)

min_distance, max_distance = min(distance_list), max(distance_list)
print(max_distance,min_distance)

start = m

mini,maxi = [],[]
for i in range(len(distance_list)):

    if distance_list[i] == min_distance:
        if (start + i) >= p:
            mini.append(start + i + 1 )
        else:
            mini.append(start + i )
    if distance_list[i] == max_distance:
        if (start + i) >= p:
            maxi.append(start + i + 1)
        else:
            maxi.append(start + i)

print(*mini)
print(*maxi)



