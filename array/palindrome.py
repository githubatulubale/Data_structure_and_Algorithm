def palindrome(num):
    rev = 0
    while num > 0:
        digit = num % 10
        rev = rev * 10 + digit
        num //= 10
    return rev    


num = int(input()) 
obj = palindrome(num) 
print(obj)  