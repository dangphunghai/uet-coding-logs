n = int(input())
D = {}
for i in range(n):
  key, value = input().split()
  D[key] = value
k = int(input())
R = {}
for key, value in D.items():
  if int(value) > k:
    R[key] = value
if len(R) == 0:
  print("EMPTY")
else:
  for key in sorted(R):
    print(key,R[key])
    

