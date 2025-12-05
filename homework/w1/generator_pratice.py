def g1():
    print("a", end=" ")
    b=yield 1

    print(b,end=" ")
    yield 2

    print("c", end=" ")
    yield 3

g=g1()
print(next(g)) #a 1
print(g.send("传入"))#传入 2
print(next(g)) #c 3


def g2():
    a,b=0,1
    while True:
        yield a
        print("hello")
        a,b=b,a+b

f=g2()
print(next(f)) #0
print(next(f)) #hello
               #1
print(next(f)) #hello
               #1

h=g2()
print(next(h),next(h),next(h)) #hello
                               #hello
                               #0 1 1
import random
def permunation(n):
    a = [None] * n
    for i in range(n):

        r = random.randint(1, n)  # [1,i]
        while r in a:
            r = random.randint(1, n)
        a[i] = r
    return a

p=permunation(5)
print(p)
