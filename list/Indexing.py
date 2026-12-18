marks = [12,34,65,42,10]
print(marks)
print(marks[2],"\n")       #element accessible hai by indexing

n= len(marks)         #gives length of function
print("length of list marks is ",n)

#last element acess
print(marks[n-1],"\n")

#Python allow negative Indexing
print("Python allow negative Indexing")
print(marks[-1])
print(marks[-2])

#Updating elements
print("\nUpdating elements")
print("before badal: ",marks,"\n")
marks[2]=94
print("after badal: ",marks)