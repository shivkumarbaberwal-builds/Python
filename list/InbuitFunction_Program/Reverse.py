num=[1,2,3,4,5]
n=len(num)
for i in range(n):
    print(num[n-1-i])  #ye bas reverse print karega actual list change nahi hogi

#Using reverse function
num.reverse()  #ye actual list ko reverse kar dega
print(num)     #ye actual list ko reverse kar dega