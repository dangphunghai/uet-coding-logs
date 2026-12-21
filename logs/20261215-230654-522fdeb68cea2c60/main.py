def binary_search(arr, left, right, target):
  left = 0
  right = len(arr) - 1
  while target in arr:
    for i in range (len(arr)-1):
      tb = (left + right) // 2
      if target > arr[tb]:
        left = tb + 1
      elif target < arr[tb]:
        right = tb -1
      elif target == arr[tb]:
        return i
  return -1
arr = list(map(int,input().split()))
target = int(input())
