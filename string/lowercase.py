class lowercase:

    def access(self):
        self.s = "Atul"   

class prilower(lowercase):

    def lower(self):
        super().access()   
        a = self.s.lower()  
        b = self.s.upper() 
        return a, b


obj = prilower()
print(obj.lower())  
