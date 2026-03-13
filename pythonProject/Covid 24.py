def remaining_virusus(h):
    if h % 2 == 0 and h % 3 == 0:
        return 0
    elif h % 2 == 0:
        return 16
    elif h % 3 == 0:
        return 5
    else:
        return 1

hours = int(input().strip())

print(remaining_virusus(hours))