#Find the second largest number form a list of integers


#Method 1: Using built-in functions: -----------------------------------------------

#Approach/Algorith:
    # 1. Remove duplicate form the list
    # 2. Sort the list 
    # 3. Get the second last value 


def second_largest(numbers):
    unique_values = set(numbers)  #remveduplicate
    sorted_values = sorted(unique_values)   #sort numbers
    second_largest = sorted_values[-2]
    
    return second_largest

print(second_largest([2, 3, 6, 1, -1, 0, -4, 4, 11, 22, 33, 00]))


#OR:


def second_largest(numbers):
    return sorted(set(numbers))[-2]

print(second_largest([2, 3, 6, 1, -1, 0, -4, 4, 11, 22, 33, 00]))



#Method 2: Using sorting algorithm: -------------------------------------------

#Approach:
    # 1. Create a new list
    # 2. Traverse through the origional list 
    # 3. Append the unique values in it
    # 4. Sort the list using sorting algorithm
    # 5. Access the second largest
    
    
def second_largest(numbers):
    num_list = []
    for num in numbers:
        if num not in num_list:
            num_list.append(num)
            
    for i in range(len(num_list)-1):
        for j in range(i, len(num_list)):
          if num_list[i] > num_list[j]:
            temp = num_list[i]
            num_list[i]=num_list[j]
            num_list[j] = temp
            
    print(num_list)
    return num_list[-2]
    
            
print(second_largest([6, 5, 4, 3, 2,1,-1, -2, -3, 0, 5, 11, 10]))



#Method 3: Using just loops and logic:------------------------------------------
print("\n")

def second_largest(numbers):
    largest = float("-inf")
    second_largest = float("-inf")
    for num in numbers:
        if num > largest:
            second_largest = largest
            largest = num
        elif num != largest and num > second_largest:
            second_largest = num
            
    if second_largest == float("-inf"):
        return None

    return second_largest
    

print(second_largest([6, 5, 4, 3, 2, 1,-1, -2, -3, 0, 5, 11, 10]))