a = float(input())
b = float(input())
c = float(input())
delta = (b*b)-4*a*c
if a == 0:
  if b == 0:
    if c != 0:
      print("Vo nghiem")
    else:
      print("Vo so nghiem")
  else:
    x = -c/b
    print("Nghiem x =",f"{x:.2f}")