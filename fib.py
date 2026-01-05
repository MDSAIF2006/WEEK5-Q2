n = int(input("Enter a number:"))
if n==0:
    print("Fibonacci series:",n)
else:
    n1=0
    n2=1
    print("Fibonacci series:",n1,n2,end=" ")
    for i in range(2,n):
        n3=n1+n2
        print(n3,end=" ")
        n1=n2
        n2=n3
