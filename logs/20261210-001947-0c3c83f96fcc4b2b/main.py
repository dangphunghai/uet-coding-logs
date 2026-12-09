ds = input().split()
d = {}
for i in range(0, len(ds), 2):
  d[ds[i+1]] = ds[i]
print(d)