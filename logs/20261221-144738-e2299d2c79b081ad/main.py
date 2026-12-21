n , k = map(int,input().split())
buoc = 0
if n % 2 == 0:
  buoc = n / 2
elif n < 0:
  if abs(n) % 2 == 0:
    buoc = n / 2
  elif abs(n) % 2 != 0:
    buoc += 1
    k +=1
else:
  buoc += 1
  k += 1
if buoc == k:
  print("YES")
else:
  print("NO")