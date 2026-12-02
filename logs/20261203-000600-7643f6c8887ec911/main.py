def sum_of_digits(n: int) -> int:
  s=str(n)
  tong = 0
  for i in range(len(s)):
    tong = tong + n[i]
    i = i + 1
  return tong
n = int(input())
print(sum_of_digits(n))