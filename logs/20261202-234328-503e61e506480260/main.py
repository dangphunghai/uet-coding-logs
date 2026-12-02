def hamming_distance(x: int, y: int) -> int:
  dem = 0
  while x > 0 and y > 0:
    bit_x = x % 2
    bit_y = y % 2
    if bit_x != bit_y:
      dem = dem + 1
    x = x // 2
    y = y // 2
  return (dem)
      

x, y = map(int, input().split())
print(hamming_distance(x, y))