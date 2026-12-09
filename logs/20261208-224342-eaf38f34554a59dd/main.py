d = list(map(int, input().split()))
for i in range(len(d)):
  for j in range(i):
    if d[i] == d[j]:
      d.remove(d[i])
print(d)
    
