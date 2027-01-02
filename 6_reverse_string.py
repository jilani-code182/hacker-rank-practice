# Reverse the given string 

#Approach:
    # 1. Use the loop 
    # 2. Run loop in opposite direction 
    # 3. Access the characters from last and add it to a new variable
    # 4. Return the variable

#In short:
    # 1. Run loop in opposite direction
    # 2. Access the char from last and store it in a variable


def reverse(text):
    reversed = ""
    for i in range(len(text)-1, -1, -1):
        reversed += text[i]
    return reversed

print(reverse("Python"))

