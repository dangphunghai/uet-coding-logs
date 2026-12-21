ds = list(map(int,input().split()))
dem = {}
for i in ds:
  dem[i] = dem.get(i, 0) + 1
lan_max = 0
kq = 0
for so, so_lan in dem:
  if so_lan > lan_max:
    kq = so
    lan_ max = so_lan
  elif so_lan = lan_max:
      break
print(kq,lan_max)
