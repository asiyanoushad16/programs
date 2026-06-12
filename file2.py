file = open("view.txt", "w")
file.write("Hello World")
file.close()

print("File created successfully")

file=open("view.txt","r")
print(file.read())
file.close