def RecMax(L):
    if (type(L) is not list) or (len(L) < 1):
        return None
    if len(L) == 1:
        if type(L[0]) is list:
            return max(L[0])
        else:
            return L[0]
    else:
        if type(L[0]) is list:
            return max(max(L[0]),RecMax(L[1:]))
        else:
            return max(L[0], RecMax(L[1:]))




print(RecMax([[1,2,3,4],[3,200,130,301],[29,10,100,21]]))

