n = [5,7,4,8,2,1,9]
print("list is ",n)

print("1st: ",n[1:4])  #ye 1 se 4-1 tak print karega.

print("2nd: ",n[ : 4]) #ye 0 se 4-1 tak print karega.

print("3rd: ",n[2: ])  #ye 2 se last tak print karega.

print("4th: ",n[ : ])  #ye 0 se last tak print karega.

print("5th: ",n[1:5:2]) #ye 1 se 5-1 tak print karega but step size 2 hoga.

print("6th: ",n[ : : 2]) #ye 0 se last tak print karega but step size 2 hoga.

print("7th: ",  n[ : : -1]) #ye list ko reverse print karega.
