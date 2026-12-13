ds = map(int,input().split())
tong = 0
n = len(list(ds))
for i in range(n):
  tong = tong + ds[i]
if tong < 0:
  print("0")
else:
  print(tong)