# 1	Print Hello, Python! on the screen.	
# print("Hello ! Python")

# 2	Take a user's name as input and print a welcome message.
# name = input("Enter your name : ")
# print("My name is ",name)

# 3	Take two numbers and print their sum, difference, product, and division.
# a = float(input("Enter the first number: "))
# b = float(input("Enter the first number: "))
# def difference(a,b):
#     gap=a-b
#     return gap

# def sum(a,b):
#     addi=a+b
#     return addi

# def devidFun(a,b):
#     dev=a/b
#     return dev

# def productFun(a,b):
#     pro=a*b
#     return pro

# resultadd = sum(a,b)
# resultdifference = difference(a,b)
# resultMultiple = productFun(a,b)
# resultDevide = devidFun(a,b)

# print("The sum of given numbers is: ",resultadd)
# print("The difference of given numbers is: ", resultdifference)
# print("The product of given numbers is: ", resultMultiple)
# print("The devide of given numbers is: ", resultDevide)


# 4	Check whether a number is even or odd.	
# a = float(input("Enter the number: "))
# if(a%2==0):
#     print("It is even number")
# else:
#     print("It is odd number")


# 5	Find the largest of three numbers.
# a = float(input("Enter the first number1: "))
# b = float(input("Enter the first number2: "))
# c = float(input("Enter the first number3: "))

# smallest = min(a,b,c)
# largest = max(a,b,c)
# print("Smallest number is: ", smallest)
# print("Largest number is: ", largest)

# 6	Print numbers from 1 to 10 using a loop.
# 7	Calculate the sum of numbers from 1 to n.
# n = int(input("Enter the value of n: "))
# total=0
# for i in range(1,n+1):
#     total=total+i
# print(total)    

# 8	Reverse a string without using [::-1].
# s = input("Enter a string: ")
# reverse = ""
# for char in s:
#     reverse = char + reverse
# print("Reversed string:", reverse)

# 9	Count the vowels in a string.
# s = input("Enter a string: ")
# count = 0
# for char in s:
#     if char.lower() in "aeiou":
#         count += 1
# print("Number of vowels =", count)

# 10	Find the factorial of a number using a loop.

n = int(input("Enter a number: "))
factorial = 1
for i in range(1, n + 1):
    factorial = factorial * i
print("Factorial =", factorial)

