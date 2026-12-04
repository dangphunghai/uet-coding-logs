def fib(n: int) -> int:
  while n >= 2:
    a0 = 0
    a1 = 1
    for i in range(1,n+1):
      fib = a0 + a1
      a0 = a1
      a1 = fib
      i = i + 1
      if i == n:
        return a1
        break


n = int(input())
print(fib(n))