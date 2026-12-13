ds = input().split()
a = True #gan kq tang la a
b = True #gan kq giam la b
while len(ds) > 0:
  for i in range(len(ds)):
    if ds[i+1] > ds[i]:
      b = False
      i = i + 1
    elif ds[i+1] < ds[i]:
      a = False
      i = i + 1
if a == True and b == False:
  print("Tang")
elif a == False and b == True:
  print("Giam")
else:
  print(" Vo danh")