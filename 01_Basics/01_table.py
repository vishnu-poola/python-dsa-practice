n=int(input("enter the value: "))
def tables(n):
    for i in range(1,11):
        print(f"{n} x {i} = {n*i}")
tables(n)