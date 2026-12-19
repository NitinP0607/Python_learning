# def gMean (a,b):
#     mean = (a*b)/(a+b)
#     print(mean)

# def isGreet(a,b):
#     if(a>b):
#         print("First number is greater than second number")    
#     else:
#         print("Second number is greater than or equal to first number")    
# def isLess(a,b):
#     pass
# a=3
# b=2
# c=5
# d=10
# gMean(a,b)
# isGreet(a,b)
# gMean(c,d)
# isGreet(c,d)
# isLess(a,b)

"""def average(*numbers):
    print(type(numbers))
    sum=0
    for i in numbers:
        sum= sum + i
    print(sum/len(numbers))

average(1,45,56,89,89)"""

# ENUMERATED FUNCTION
marks = [45, 78, 89, 90, 56]

for index, mark in enumerate(marks):
    print(f"Index: {index}, Mark: {mark}")