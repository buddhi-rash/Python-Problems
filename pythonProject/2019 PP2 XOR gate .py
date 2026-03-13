def XOR(A,B):
    if A != B:
        return 1
    return 0

def create_inputs(k):
    inputs = []
    for i in range(1,2**k):
        binary_value = f"{i:0{k}b}"
        inputs.append(binary_value)
    return inputs

print(create_inputs(4))

def get_result(A,B,remain):
    if len(remain) == 0:
        return XOR(A,B)
    A = XOR(A,B)
    B = remain.pop(0)
    return get_result(A,B,remain)

