def dynamicArray(n, queries):
    # Write your code here
    arr = [[] for _ in range(n)]
    last_answer = 0
    la = []
    for q in queries:
        a,x,y = map(int,q.split())
        idx = (x^last_answer) % n
        if a == 1:
            arr[idx].append(y)
        else:
            last_answer = arr[idx][y % (len(arr[idx]))]
            la.append(last_answer)
    return la