def uses_only(word: str, available: str) -> bool:
  word = word.lower()
  available = available.lower()
  for i in range(len(word)):
       if word[i] not in available:
         return False
     return True
def uses_all(word: str, required: str) -> bool:
  word = word.lower()
  required = required.lower()
  for t in range (len(letter)):
       if required[t] not in word:
         return False
    return True  
word = input()
letters = input()
print(uses_only(word, letters))
print(uses_all(word, letters))