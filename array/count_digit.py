def count_digit(num):
    count =  1
    while num > 0:
        digit = num % 10
        count += 1
        num //=10

    return count-1    

num = int(input("Enter the number:"))
print(count_digit(num))