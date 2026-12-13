ds1 = list(map(int,input().split()))
ds2 = list(map(int,input().split()))
chung = []
for i in ds1:
  if i in ds2 and (i not in chung):
     chung.append(i)
print(chung)
  