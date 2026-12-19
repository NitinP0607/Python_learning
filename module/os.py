import os

print(os.getcwd()) # current working directory
os.chdir("DSA") # change directory
print(os.getcwd()) # current working directory
print(os.listdir(".")) # list of files and directories in the current directory
# os.makedirs("a/b/c", exist_ok=True) create directories recursively



# os.mkdir("Dummy Folder") # create a directory
# os.chdir("Dummy Folder") # change directory to Dummy Folder  
# for i in range(1,10): 
#     # os.mkdir(f"Nitin {i}")
#     print(os.listdir(".")) # list of files and directories in the current directory

for root, dirs, files in os.walk("Dummy Folder"):
    print("Folder:", root)
    for f in files:
        print("   File:", f)