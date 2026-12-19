"""a = int(input("Enter a number: "))

if (a<5 or a>10):
    raise ValueError("The number is not in the range of 5 to 10")
else:
    print("The number is in the range of 5 to 10") """

class customError(Exception):
    pass

s= input("Enter a string: ")

if s.lower() != "quit":
    raise customError("Input is anvalid")
print("Please enter valid input")  

 