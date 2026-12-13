n = int(input())
for i in range(n):
  key, value = map(str,input().split())
k = int(input())
for i in range(n):
  if int(value) > k:
    print(key,value)
    