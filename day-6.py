#1. check weather the number is positive or negative

'''
num = int(input())
if num > -1:
    print("+ve number")
else:
    print("-ve number")
'''
# 2. check weather the person is eligible for vote or not
'''
age = int(input())
if age > 17:
    print("Eligible for vote")
else:
    print("Not eligible for vote")
'''
#3. find the weather the number is even or odd
'''
num = int(input())
if num%2 == 0:
    print("even")
else:
    print("odd")
'''
#4. check if number is divisible with 3
'''
num = int(input())
if num % 3:
    print("Not divisible by 3")
else:
    print("Divisible by 3")
'''
'''
n = int(input())
if n%3 == 0 and n%5 == 0:
    print("Fizzbuzz")
else:
    print ("Buzz")
'''
'''
# IF -ELIF -ELSE
# check number is positive, negative or zero
n = int(input())
if n % 3 == 0:
    print("FIZZ")
elif n % 5 == 0:
    print("BUZZ")
elif n % 3 == 0 and n % 5 == 0:
    print("FIZZBUZZ")
else:
    print("invalid")
'''
n = int(input())
if n % 2 == 0 and n > 0:
    print("+ve even")
elif n % 2 == 1 and n > 0:
    print("+ve odd")
elif n % 2 == 0 and n < 0:
    print("-ve even")
elif n % 2 == 0 and n < 0:
    print("-ve odd")
else:
    print("it is zero")
    

