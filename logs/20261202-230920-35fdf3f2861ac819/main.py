def is_prime_number(x):
  if x < 2:
    return False
  for i in range(2,x):
    if x % i == 0:
      return False
  else:
      return True

x = int(input())
print(is_prime_number(x))