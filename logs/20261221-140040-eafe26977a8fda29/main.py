n = int(input())
sont = False
if n > 0:
  for i in range(2,n):
    if n % i == 0:
      sont = False
    else:
      sont = True
if sont == True:
  print("True")
else:
  print("False")

  
