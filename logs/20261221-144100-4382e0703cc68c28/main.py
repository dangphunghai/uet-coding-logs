n , k = map(int,input().split())
buoc = 0
if k == 0:
  print("No")
elif k  % 2 == 0:
  buoc = k / 2
else:
  buoc += 1
  k += 1
if buoc == n:
  print("Yes")
else:
  print("No")