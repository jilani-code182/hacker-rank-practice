#Count the no. of vowel and consonat in a string

#Approach:
    # 1. Traverse through the char
    # 2. Compare them with vowel letters
    # 3. Increase the vowel and consonant count 
    
def count_vowel_consonant(text):
    vowel_count = 0
    consonant_count = 0
    for char in text.lower():
        if char in ["a", "e", "i", "o", "u"]:
            vowel_count +=1
        elif char.isalpha():
            consonant_count += 1
        else:
            pass
        
    return vowel_count, consonant_count

result = count_vowel_consonant("I learn")
print("Vowel: ", result[0])
print("Consonant: ", result[1])

