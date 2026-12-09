n = list(map(int, input().split()))
k = int(input())
kq = tuple[]
for a in n:
  for i in range(k):
    kq.append(a[i])
print(tuple(kq))
  