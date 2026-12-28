ds = list(map(int,input().split()))
x = int(input())
kq = 0
for i in range(len(ds)):
  for j in range(i+1,len(ds)):
    a = ds[i]
    b = ds[j]
    if a + b == x:
      kq += 1
print(kq)