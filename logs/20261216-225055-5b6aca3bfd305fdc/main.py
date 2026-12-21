ds = list(map(int,input().split()))
dai = 1
kq = []
for i in range(1,len(ds)):
  if ds[i] > ds[i-1]:
    dai +=1
  elif ds[i] < ds[i-1]:
      kq.append(dai)
      dai = 0
print(max(kq))
  