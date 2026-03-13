def reversePrint(llist):
    # Write your code here
    l = []
    current = llist

    while current:
        l.append(current.data)
        current = current.next

    l.reverse()
    for ele in l:
        print(ele)