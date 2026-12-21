def binary_search(arr, left, right, target):
  while left <= right:
      tb = (left + right) // 2
      if target > arr[tb]:
        left = tb + 1
      elif target < arr[tb]:
        right = tb -1
      elif target == arr[tb]:
        return tb+1
  return -1
arr = list(map(int,input().split()))
target = int(input())
print(binary_search(arr, 0, len(arr)-1, target))