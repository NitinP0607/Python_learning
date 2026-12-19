# name = "Abhishek"   # type str
# age = 20            # type int
# passed = True       # type bool

# Color = "yellow"    # valid variable name
# cOlor = "red"       # valid variable name
# _color = "blue"     # valid variable name

# # 5color = "green"    
# # $color = "orange"  

# NameOfCity = "Mumbai"       # Pascal case
# nameOfCity = "Berlin"       # Camel case
# name_of_city = "Moscow"     # Snake case

# a=1
# nittu=9
# name="nittu"

# print(a,nittu,name)


# icecream = "Vanilla"    # global variable
# def foods():
#     vegetable = "Potato"    # local variable
#     fruit = "Lichi"         # local variable
#     print(vegetable + " is a local variable value.")
#     print(icecream + " is a global variable value.")
#     print(fruit + " is a local variable value.")
 
# foods()

x = 40

def myFun():
    global x
    x=20

myFun()
print(x)