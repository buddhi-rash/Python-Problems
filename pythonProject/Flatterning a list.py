#flatterining a list

#Defining a flatternin function using recursion

def flat(list_1):
    flat_list = []

    for obj in list_1:

        if type(obj) is list:
            flat_list.extend(flat(obj))

        else:
            flat_list.append(obj)

    return flat_list


list_1=eval(input())

print(flat(list_1))