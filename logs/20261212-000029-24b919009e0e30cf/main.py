ds = list(map(int,input().split()))
kq = 0
dai = len(ds)
for i in range(1,dai-1):
  if ds[i] > ds[i+1] and ds[i] > ds[i-1]:
    kq = kq + ds[i]
print(kq)
