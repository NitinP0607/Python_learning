# f = open('file.txt', 'r')
# # print(f)
# text = f.read()
# print(text, "\n")
# f.close() 


# # Write mode
# f = open('file2.txt', 'w')
# f.write('Hello, this is a test file.\n')
# f.close()

# # Append mode

# f = open('file.txt', 'a')
# f.write("My age is 24 and date of birth is 1999-12-31.\n")
# f.close()     

f=open('file.txt', 'r')
while True:
    line = f.readline()
    if not line:
        break
    print(line)