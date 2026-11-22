# for i in range(12):
#     print("5 X ", i+1, "=", 5*(i+1))
#     if i==9:
#         break

# print("Loop completed")    

# for i in range(12):
#     if (i==10):
#         break
#     print("5 X ", i+1, "=", 5*(i+1))
    

# print("Loop completed") 

# for i in range(12):
#     if (i==10):
#         print("skip the iteration")
#         continue
# print("5 X ", i+1, "=", 5*(i+1))

# for i in range(6):
#     print(i)

# else:
#     print("Sorry no i")    

a = input("Enter a number:")
print(f"Multiplication of table {a} is:  ")

try:
    for i in range(1,11):
        print(f"{int(a)} X {i} = {int(a)*i}")
except Exception as e:
    print("Please enter a valid number")

print("Some important code of program")
