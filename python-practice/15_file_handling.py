file_name = "sample.txt"
with open(file_name, "w", encoding="utf-8") as file:
    file.write("Hello Dhinesh!\n")
    file.write("Learning Python file handling.\n")
with open(file_name, "r", encoding="utf-8") as file:
    content = file.read()
print("File content:")
print(content)
