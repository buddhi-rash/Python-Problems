def paths(prev_paths,n,total_paths):
    if sum(prev_paths) == n:
        total_paths.append(prev_paths)
    elif sum(prev_paths) > n:
        return

    for i in range(1,4):
        paths(prev_paths+[i],n,total_paths)
    return total_paths

print(paths([],5,[]))