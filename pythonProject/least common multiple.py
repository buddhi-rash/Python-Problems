def lcm(a,b):
    for i in range(1,a+1):
        if (b*i) % a == 0:
            lcm = b*i
            break
    return lcm


t = int(input().strip())
for a0 in range(t):
    n = int(input().strip())
    cm = 1
    for j in range(2,n+1):
        cm = lcm(j,cm)
    print(cm)
