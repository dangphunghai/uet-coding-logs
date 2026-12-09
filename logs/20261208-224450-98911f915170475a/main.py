d = list(map(int, input().split()))
for i in range(len(d)):
  for j in range(i):
    if d[i] == d[j-1]:
      d.remove(d[i])
print(d)
    
