def index_of_k(arr, k) -> int:
  while k in arr:
    for i in range(len(arr)):
      if k == arr[i]:
        return i+1
  return -1


    
arr = list(map(int, input().split()))
k = int(input())
print (index_of_k(arr, k))