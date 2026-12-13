ds = list(map(int,input().split()))
a = True #gan kq tang la a
b = True #gan kq giam la b
for i in range(len(ds)-1):
    if ds[i+1] >= ds[i]:
      b = False
    elif ds[i+1] <= ds[i]:
      a = False
if a == True and b == False:
  print("Tang")
elif a == False and b == True:
  print("Giam")
else:
  print(" Vo danh")