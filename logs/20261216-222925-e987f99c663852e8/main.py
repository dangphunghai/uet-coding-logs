ds = list(map(int,input().split()))
dem = {}
for i in ds:
  dem[i] = dem.get(i, 0) + 1
lan_max = 0
kq = 0
for so, so_lan in dem.items():
  if so_lan > lan_max:
    kq = so
    lan_max = so_lan
print(f"{kq} xuat hien nhieu nhat, som nhat, {lan_max} lan")
