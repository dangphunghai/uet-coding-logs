chuoi = input().split()
for i in chuoi:
  dem[i] = dem.get(i,0) + 1
print(dem)