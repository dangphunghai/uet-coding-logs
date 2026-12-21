chuoi = list(map(str,input().split()))
tu = str(input())
kq = 0
for i in range(len(chuoi)):
  if chuoi[i] == tu:
    kq += 1
print(kq)
    