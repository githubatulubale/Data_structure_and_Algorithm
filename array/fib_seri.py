def fibnosis():
    z = int(input())
    a = 0 
    b = 1
    print(a)
    print(b)
    for i in range(z):
        add = a + b
        print(add)
        a, b = b, add

fibnosis()