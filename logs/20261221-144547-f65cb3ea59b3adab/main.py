n , k = map(int,input().split())
buoc = 0
elif n % 2 == 0:
  buoc = n / 2
else:
  buoc += 1
  k += 1
if buoc == k:
  print("YES)
else:
  print("NO")