from collections import Counter

list_1 = list(map(int,input().split()))
list_2 = list(map(int,input().split()))

counter_1 = Counter(list_1)
counter_2 = Counter(list_2)

missing = []
for key in counter_2.keys():
    if counter_1[key] != counter_2[key]:
        missing.append(key)
missing.sort()
print(missing)