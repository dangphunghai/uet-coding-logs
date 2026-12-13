ds = list(map(int,input().split()))
le = {}
chan = {}
for i in range(len(ds)):
  if ds[i] % 2 == 0:
    chan.append(i)
  else:
    le.append(i)
print(tuple(chan))
print(tuple(le))