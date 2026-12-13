def sum_scores_by_course(ds):
  kq = {}
  for course, score in ds:
    if course in ds:
      kq[course] += score
    else:
      kq[course] = score
  return(kq)

  
    