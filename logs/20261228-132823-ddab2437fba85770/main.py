def bubble_sort(arr:list):
  n = len(arr)
  for i in range(n):
    for j in range(n-1-i):
      if arr[j+1] < arr[j]:
        arr[j+1], arr[j] = arr[j], arr[j+1]
  return arr

arr = list(map(int,input().split()))
kq = bubble_sort(arr)
for x in kq:
  print(x,end=" ")