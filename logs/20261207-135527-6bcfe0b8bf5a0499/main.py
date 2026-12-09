def index_of_k(arr, k) -> int:
  a = str(arr)
   if k not in len(arr):
     return -1
  for i in range(1,len(a)):
    if arr[i] == k:
      return i
    
    

arr = list(map(int, input().split()))
k = int(input())
print (index_of_k(arr, k))