class factorial:
    
    def __init__(self,a):
        self.a = a
        self.fact = 1
        for i in range(1,a+1):
            self.fact = self.fact * i

    def __str__(self):
        return f"{self.a} is {self.fact}"



obj = factorial(4) 
print(obj)       
