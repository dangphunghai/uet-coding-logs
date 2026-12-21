ds = eval(input())
diem = [1]*len(ds)
for i in range(len(ds)):
  for j in range(i):
    if ds[i] < ds[j]:
      if diem[j] + 1 > diem[i]:
        diem[i] = diem[j] + 1
print(max(diem))