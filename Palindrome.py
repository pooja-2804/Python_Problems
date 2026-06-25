def fun(n,rev=0):
    if n==0:
        return rev
    return fun(n//10,rev*10+n%10)
n=1518
if n==fun(n):
    print("palindrome")
else:
    print("not a palindrome")
