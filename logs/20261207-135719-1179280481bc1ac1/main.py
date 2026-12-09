def index_of_k(arr, k) -> int:
   if k not in len(arr):
     return -1
  for i in range(1,len(arr)+1):
      if arr[i-1] == k:
         return i
  return -1
    
    

arr = list(map(int, input().split()))
k = int(input())
print (index_of_k(arr, k))