ds = list(map(int,input().split()))
dem = {}
for i in ds:
  dem[i] = dem[i].get(i,0) + 1
print(dem)