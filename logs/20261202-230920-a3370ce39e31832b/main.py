def swap(a, b):
  return(b,a)
   

a,b = map(int,input().split())
x,y = swap(a,b)
print(x,y)