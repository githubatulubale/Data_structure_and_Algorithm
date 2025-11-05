def string():
    s = "I am from Pune! 3 and i am going to gova"
    joint = '' 
    for i in s:
        if i.isalpha():
                joint = joint + i
    
    print(joint)  
    if joint == joint[::-1]:
        print("palindrome") 
    else:
        print("not palindrome")     


string()        