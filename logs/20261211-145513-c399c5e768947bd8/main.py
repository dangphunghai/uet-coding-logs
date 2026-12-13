ds = map(int,input().split())
tong = 0
day = list(ds)
n= len(day)
for i in range(n):
  tong = tong + day[i]
if tong < 0:
  print("0")
else:
  print(tong)