def even(n):
    for i in range(1,n):
        if i%2==0:
            continue
        print(i)
n=int(input("enter the number:"))
even(n)