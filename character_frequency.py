#Count the frequency of each character in a given string 

def character_frequency(text):
    freq = {}
    for char in text.lower():
        if char in freq:
            freq[char] += 1
        else:
            freq[char]=1
    return freq

print(character_frequency("Jilani"))