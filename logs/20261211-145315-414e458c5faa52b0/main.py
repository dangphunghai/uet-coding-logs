ds = list(map(int,input().slpit()))
tong = 0
n = len(ds)
for i in range(n):
  tong = tong + ds[i]
if tong < 0:
  print("0")
else:
  print(tong)