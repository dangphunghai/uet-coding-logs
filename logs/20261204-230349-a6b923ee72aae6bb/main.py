def uses_only(word: str, available: str) -> bool:
     for i in range(len(word)):
       if word[i] in letter:
         return True
     return False
def uses_all(word: str, required: str) -> bool:
     for t in range (len(letter)):
       if letter[t] not in word:
         return False
    return True  
word = str(input())
letters = str(input())
print(uses_only(word, letters))
print(uses_all(word, letters))