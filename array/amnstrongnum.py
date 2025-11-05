num = int(input("Enter a number: "))
n = num
size = len(str(n))
total = 0
while num > 0:
    digit = num % 10
    total = total + digit ** size
    num //= 10

if total == n:
    print("Armstrong Number")
else:
    print("Not an Armstrong Number")