def fibonacci():
    a,b=0,1
    while True:
        yield a
        a,b=b,a+b
fibo=fibonacci()
print(next(fibo))
print(next(fibo))
print("Hello")
print(next(fibo))
print(next(fibo))
print("Hello")
print(next(fibo))
print(next(fibo))