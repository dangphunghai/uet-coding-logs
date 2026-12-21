def count_occurrences(arr: list, x: int):
  lan = 0
  for i in range (len(arr)-1):
    if arr[i] == x:
      lan += 1
  return lan
arr = list(map(int,input().split()))
x = int(input())
print(count_occurrences(arr: list, x: int))
