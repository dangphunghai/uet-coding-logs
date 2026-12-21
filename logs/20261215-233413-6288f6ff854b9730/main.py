def bubble_sort(arr:list):
  n = len(arr)
  for i in range(n):
    for j in range(n-1-i):
      if arr[j+1] < arr[j]:
        arr[j+1], arr[j] = arr[j], arr[j+1]
  kq = (arr,end=" ")  
  return kq
arr = list(map(int,input().split()))
print(bubble_sort(arr))