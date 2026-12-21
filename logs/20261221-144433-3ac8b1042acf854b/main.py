n , k = map(int,input().split())
buoc = 0
if n == 0:
  print("No")
elif n  % 2 == 0:
  buoc = n / 2
else:
  buoc += 1
  k += 1
if buoc == n:
  print("Yes")
else:
  print("No")