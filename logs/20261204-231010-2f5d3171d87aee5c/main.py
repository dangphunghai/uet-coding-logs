def uses_only(word: str, available: str) -> bool:
  word = lower(word)
  available = lower(available)
     for i in range(len(word)):
       if word[i] in available:
         return True
     return False
def uses_all(word: str, required: str) -> bool:
  word = lower(word)
  required = lower(required)
     for t in range (len(letter)):
       if required[t] not in word:
         return False
    return True  
word = str(input())
letters = str(input())
print(uses_only(word, letters))
print(uses_all(word, letters))