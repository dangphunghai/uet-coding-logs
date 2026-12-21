ds = eval(input())
dai = 1
kq = []
for i in range(1,len(ds)):
  if ds[i] > ds[i-1]:
    dai +=1
  else:
      kq.append(dai)
      dai = 1
kq.append(dai)
print(max(kq))
  