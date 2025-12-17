# Write a function that takes a list & returns a new list containing all elements of the 1st list minus all the duplicates.
# Write 2 different functions to do this:
#       (1) using a loop & constructing a list 
#       (2) using sets


#using loop
def dedupe_v1(x):
  y = []
  for i in x:
    if i not in y:
      y.append(i)
  return y

#using sets
def dedupe_v2(x):
    return list(set(x))

a = [1,2,3,4,3,2,1]
print(dedupe_v1(a))
print(dedupe_v2(a))