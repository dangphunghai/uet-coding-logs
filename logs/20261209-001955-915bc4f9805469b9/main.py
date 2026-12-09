d = {}
for i in input().split():
  key, value = i.split(":")
  d[key] = int(value)
print(d)