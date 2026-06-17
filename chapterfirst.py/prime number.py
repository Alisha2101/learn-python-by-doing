def func(n):
    for i in range(1,n):
        if i%5==0:
            continue
        print(i)
n=int(input("enter the number:"))
func(n)