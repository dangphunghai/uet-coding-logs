day = list(map(int,input().split()))
k = int(input())
kq = []
dai = len(day)
for i in range(dai):
  for j in range(i+1,dai):
    x = day[i]
    y = day[j]
    if x + y == k:
      cap = (x,y)
      if cap not in kq:
        kq.append(cap)
print(sorted(kq))
  