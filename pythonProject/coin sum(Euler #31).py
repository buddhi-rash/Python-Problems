n=[int(input()) for x in range(int(input()))]
temp=[0]*(max(n)+1)
temp[0] = 1
coins=[1, 2, 5, 10, 20, 50, 100, 200]
for coin in coins:
    for j in range(coin, max(n)+1):
        temp[j] += temp[j-coin]
for x in n:
    print(temp[x] %(10**9+7))