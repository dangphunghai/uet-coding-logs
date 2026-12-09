def index_of_k(arr, k) -> int:
   if k != len(arr):
     return -1
     
    

arr = list(map(int, input().split()))
k = int(input())
print (index_of_k(arr, k))