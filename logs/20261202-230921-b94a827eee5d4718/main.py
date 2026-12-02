def factorial(n: int) -> int:
  gt = 1
  if n == 0:
    return 1
  for i in range(1,n+1):
    gt = gt * i
    i = i + 1
  return gt
n = int(input())
print(factorial(n))