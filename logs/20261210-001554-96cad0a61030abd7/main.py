ds = list(map(int,input().split()))
dem = {}
for i in ds:
  dem[i] = dem.get(i,0) + 1
lan_max = 0
kq = 0
for so, so_lan in dem.items():
    if so_lan > lan_max or (so_lan == lan_max and so < kq):
       lan_max = so_lan
       kq = so
print(kq)
  