n = int(input())
sont = True
while n > 0:
  for i in range(2,n):
    if n % i != 0:
      sont = True
    else:
      sont = False
      break
  else:
    break
if sont == True :
  print("True")
else:
  print("False")

  
