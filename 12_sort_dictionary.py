



scores = {
    "Alice": 85,
    "Bob": 70,
    "Charlie": 95,
    "David": 60
}



items = list(scores.items())

for i in range(len(items)):
    for j in range(len(items)-i-1):
        if items[j][1] > items[j+1][1]:
            items[j], items[j+1] = items[j+1], items[j]
            
result = dict(items)
print(result)
print(type(result))
            
           

# Using built-in function

print(dict(sorted(scores.items(), key=lambda item: item[1])))
