class pri:

    def __init__(self,a):
        self.a = a

    def check_prime(self):
        for i in range(2,self.a -1):
            if self.a % i == 0:
                return "Number is not prime"
        return "Number is prime"

obj = pri(5)
print(obj.check_prime())   
