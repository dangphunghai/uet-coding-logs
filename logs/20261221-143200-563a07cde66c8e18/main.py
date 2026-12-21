n = int(input())
sont = True
if n == 1 :
  sont = False
while n < 0:
  sont = False
  
while n > 0 and n != 1:
  for i in range(2,n):
    if n % i != 0:
      sont = True
    else:
      sont = False
      break
  break
if n < 0:
  sont = False
if sont == True :
  print("True")
else:
  print("False")

  
