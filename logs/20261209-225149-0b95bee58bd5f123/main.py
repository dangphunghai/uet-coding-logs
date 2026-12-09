d = {"positives":0, "negatives":0, "zeros":0}
for i in input().split():
  if  int(i) > 0:
    d["positives"] = d["positives"] + 1
  elif int(i) < 0:
    d["negatives"] = d["negatives"] + 1
  else:
    d["zeros"] = d["zeros"] + 1
print(d)

  
