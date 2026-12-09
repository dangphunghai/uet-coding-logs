d = {}
for i in input().split():
  key, value = i.split(":")
  if key in d:
    d[key].append(value)
  else:
    d[key] = d[value]
print(d)