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
else:
  if b == 0:
    if c > 0:
      print("Vo nghiem")
    else:
      x = (-c/a)**0.5
      print("NGhiem x =",f"{x:.2f}")
  else:
    if c == 0:
      x = -b/a
      print("Nghiem x =",f"{x:.2f}")
    else:
      if delta == 0:
        x = -b/(2*a)
        print("Nghiem kep x =",f"{x:.2f}")
      elif delta < 0:
        print("Vo nghiem")
      else:
        x1 = (-b-(delta)**0.5)/(2*a)
        x2 = (-b+(delta)**0.5)/(2*a)
        print("Nghiem x1 =",f"{x1:.2f}" +",","x2 = "+f"{x2:.2f}")