#Count the frequency of element in the given list of numbers 

#Approach:
    # 1. Make a list of unique keys 
    # 2. Create a counter 
    # 3. Run a loop throuh keys
    # 4. Run loop through original number 
    # 5. Check for occurece of key in numbers
    # 6. If occuring, increase the count
    # 7. Assign key and value(count value) to the dict



def frequency_counter(numbers):
    key_list = []
    freq_dict = {}

    for num in numbers:
        if num not in key_list:
            key_list.append(num)
    
    for i in range(len(key_list)):
        count = 0
        for j in range(len(numbers)):
            if key_list[i]==numbers[j]:
                count+=1
                freq_dict[key_list[i]]=count
    
    return freq_dict

print(frequency_counter([1, 1, 2, 7, 2, 3, 3, 3, 4, 1]))



#Another way: ------------------------------------------------

#Approach:
    # 1. Initialize a frequency dict
    # 2. Traverse through the list of number
    # 3. Check if number exist in frequency dict
    # 4. If exist, increase the value, 
    # 5. if not add the value with key


def frequency_counter(numbers):
    freq= {}
    for num in numbers:
        if num in freq:
            freq[num]+=1
        else:
            freq[num]=1
            
    return freq
            
print(frequency_counter([1, 1, 2, 7, 2, 3, 3, 3, 4, 1]))