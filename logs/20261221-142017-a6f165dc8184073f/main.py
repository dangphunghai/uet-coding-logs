def is_isomorphic(a: str, b: str) -> bool:
    for i in range(len(a)):
      for j in range (len(b)):
        if a[i] == a[j] and b[i] != b[j]:
          return False
        elif b[i] == b[j] and a[i] != a[j]:
          return False
    return True
        

a, b = input().split()
print(is_isomorphic(a, b))