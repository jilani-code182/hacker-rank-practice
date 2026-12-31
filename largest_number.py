
#Find the largest number 

# Algorithm/Approach: 
    # 1. Assume the first element of the list the largest value 
    # 2. Traverse through the list 
    # 3. Compare the element of list with the largest value 
    # 4. If the value in the list is largest then update the largest value 
    # 5. Return the largest value

# In short: 
    #1. Assume the first element as largest
    #2. Traverse and compare 
    #3. Update the largest



def largest(numbers):
    largest = numbers[0]           #assuming the first element as largest
    for i in range(1, len(numbers)):  #traversing through elements 
        if numbers[i]>largest:     #comparing 
            largest = numbers[i]   #updating
          
    return largest

print(largest([11, 2, 51, 1, 2]))



#OR:---------


def largest(numbers):
    largest = numbers[0]
    for num in numbers:     #we can also use this approach, you don't need index to traverse through the list in python 
        if num>largest:
            largest = num
    return largest

print(largest([33, 44, 22, 22, 111, -22, 2]))

