n , k = map(int,input().split())
buoc = 0
if k  % 2 == 0:
  buoc = k / 2
else:
  buoc += 1
  k += 1
print(buoc)