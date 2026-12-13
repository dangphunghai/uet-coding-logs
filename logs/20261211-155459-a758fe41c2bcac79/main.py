ds = input().split()
k = int(input())
kq = []
for i in ds:
  key, value = i.split(" ")
  if int(value) > k:
    kq[key].append(value)
print(kq)
    
  