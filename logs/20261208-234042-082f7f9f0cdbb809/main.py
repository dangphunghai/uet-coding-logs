n = list(map(int, input().split()))
k = int(input())
for i in range(k):
  dau = n.pop(0)
  n.append(dau)
print(tuple(n))
  