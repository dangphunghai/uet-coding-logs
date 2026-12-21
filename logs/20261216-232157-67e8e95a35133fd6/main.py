chuoi = input().lower().split()
tu = input().lower()
kq = 0
tu_sach = chuoi.strip(".")
for i in range(len(chuoi)):
  if tu_sach[i] == tu:
    kq += 1
print(kq)
    