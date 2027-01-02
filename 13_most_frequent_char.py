



text = "Hippopotamus".lower()

freq = {}

for char in text:
    if char in freq:
        freq[char] +=1
    else:
        freq[char] = 1
        
try:
   highest  = max(freq, key=lambda num: freq[num])
   print(highest)
except ValueError:
    print(None)
    




