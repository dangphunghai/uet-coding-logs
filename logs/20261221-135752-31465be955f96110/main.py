n = int(input())
while n > 0:
  for i in range(2,n):
    if n % i == 0:
      sont = True
      break
    else:
      sont = False
      break
if sont == True:
  print("True")