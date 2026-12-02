def is_perfect_number(x:int) -> bool:
  tong = 0
  while x > 0:
    for i in range (1,x):
      if x % i == 0:
        tong = tong + i
  return tong

x = int(input())
print(is_perfect_number(x))