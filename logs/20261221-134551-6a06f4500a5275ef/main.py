a = int(input())
b = int(input())
c = int(input())
delta = (b*b)-4*a*c
if a == 0:
  if b == 0:
    if c != 0:
      print("Vo nghiem")
    else:
      print("Vo so nghiem")
  else:
    