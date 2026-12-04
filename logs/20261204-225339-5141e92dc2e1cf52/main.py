def uses_only(word: str, available: str) -> bool:
 for i in range(len(word)):
   if word[i] in letter:
     return True
   elif word[i] not in letter:
     return False

def uses_all(word: str, required: str) -> bool:
 

word = str(input())
letters = str(input())
print(uses_only(word, letters))
print(uses_all(word, letters))