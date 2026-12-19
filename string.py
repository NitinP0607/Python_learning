# name = "nitin"
# age = "20"
# # Concatenation of string 
# print("My name is " + name + " and I am " + age + " years old.") 


# # for char in name:
# #     print(char)

# # for num in age:
# #     print(num)   
# # 
# # Slicing
# # print(name[-4:-2]) 

# print(name.upper())
# print(name.lower())

# 1. Reverse a string without using slicing

# str = input("Enter a string: ")

# def reverse_string(s):
#     reversed_str = ""
#     for char in s:
#         reversed_str = char + reversed_str
#     return reversed_str

# print("Reversed string:", reverse_string(str))          

# 2. Check whether a string is a palindrome without converting it into a list.
str1 = input("Enter a string: ")

def is_palindrome(s):
    str2 = s.lower()

    if str2 == str2[::-1]:
        return "The string is a palindrome."
    else:
        return "The string is not a palindrome."

result = is_palindrome(str1)
print(result)