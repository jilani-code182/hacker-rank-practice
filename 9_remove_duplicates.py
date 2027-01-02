

list = [1, 2, 4, 2, 4, 5]

def remove_duplicate(list):
    new_list = []
    for ele in list:
        if ele not in new_list:
            new_list.append(ele)
    return new_list

print(remove_duplicate(list))
        