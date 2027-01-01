# Program to find the number of even and odd in a list

#Approach/Algorith:
    # 1. Traverse through elements 
    # 2. Check even or odd 
    # 3. Increase the count


def count_even_odd(numbers):
    even_count = 0
    odd_count = 0
    for num in numbers:
        if num%2==0:
            even_count+=1
        else:
            odd_count+=1
    return even_count, odd_count
    
    
even, odd = count_even_odd([2, 3, 4, 5, 6, 6, 6, -1, 0, 0])

print("Even: ", even)
print("Odd: ", odd)

