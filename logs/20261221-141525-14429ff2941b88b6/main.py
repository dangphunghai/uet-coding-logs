n = int(input())
sont = True
if n == 1 :
  sont = False
while n != 1:
  if n < 0:
    continue 
  for i in range(2,n):
    if n % i != 0:
      sont = True
    else:
      sont = False
      break
  break
if sont == True :
  print("True")
else:
  print("False")

  
