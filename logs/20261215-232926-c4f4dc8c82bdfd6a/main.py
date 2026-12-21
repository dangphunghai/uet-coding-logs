def bubble_sort(arr:list):
  n = len(arr)
  for i in range(n):
    for j in range(n-i):
      if a[j+1] < a[j]:
        a[j+1], a[j] = a[j], a[j+1]
  return arr        
arr = list(map(int,input().split()))
print(bubble_sort(arr))