def addiction_all_number(num):
    rev = 0
    while num > 0:
        digit = num % 10
        rev = rev + digit
        num //= 10

    return rev    
num = int(input())
print(addiction_all_number(num))    
