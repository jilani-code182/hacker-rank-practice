# Check whether the given string is palindrome or not


#Method 1: By using python indexing : -----------------------------------------------

#Approach:
    # 1. Reverse the string using indexing 
    # 2. Compare it wiht the origional string 
    # 3. Return the result 


def is_palindrome(text):
    if text== text[::-1]:
        return "Palindrome"
    else:
        return "Not Palindrome"
    
print(is_palindrome("Python"))




#Method 2: Using logic : ------------------------------------------------------------

#Approach:
    # 1. Reverse the string 
    # 2. Compare it with the origional string 
    # 3. Return the result  


def is_palindrome(text):
    reverse = ""
    for i in range(len(text)-1, -1, -1):
        reverse += text[i]
    
    # if text == reverse:
    #     return True
    # else:
    #     return False
    
    return text==reverse
    
print(is_palindrome("level"))



#Logic of palindrome:
    # 1. Initialize an empty string.
    # 2. Traverse the original string backwards.
    # 3. Append each character to the new string.
    # 4. Compare both strings.
    


#Method 3: Comparing the last and first character: -------------------------------------

#Approach:
    # 1. Run the forward loop half way
    # 2. Run the backward loop half way
    # 3. Compare each character, one form forward, one from backward
    # 4. If char matches, move ahead, if not then terminate and return false 
    
def is_palindrome(text):
    for i in range(len(text)//2):
        if text[i] != text[len(text)-1-i]:
            return False
    return True 

print(is_palindrome("levels"))