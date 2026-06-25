l=[]
n=int(input("Enter the number of elements:"))
for i in range(n):
    num=int(input("Enter a number:"))
    l.append(num)
target=int(input("enter target value:"))
for i in range(n):
    if l[i]==target:
        print("The element fount",i)
        break
else:
        print("element not found")