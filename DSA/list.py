# 1.  WAP to Remove duplicates without using set()

# numbers = [1, 2, 2, 3, 4, 4, 5]

# unique = []

# for num in numbers:
#     if num not in unique:
#         unique.append(num)

# print(unique)

#2 Create a list of 5 fruits and print the list.
# fruits = ["apple", "banana", "mango", "orange", "grapes"]
# print(fruits)

# 3 Create a list of numbers and print the first and last elements.

l_numbers = [10, 20, 30, 40, 50 ,60]

print("First element:", l_numbers[0])

print("Last element:", l_numbers[len(l_numbers) - 1])  
print("The length of the list is:", len(l_numbers)) 
l_numbers.append(70)
print("The length of the list after appending is:", len(l_numbers))
print(l_numbers)
l_numbers.insert(2,0)
print("The length of the list after inserting is:", len(l_numbers))
print(l_numbers)


