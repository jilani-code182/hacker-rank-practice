



list1 = [1, 2, 3, 4, 5, 5, 5]
list2 = [2, 3, 5, 6, 7]

common = []

for ele in list1:
    if ele in list2 and ele not in common:
       common.append(ele)
       
print(common)

 