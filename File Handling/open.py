'''

open("File name.txt", "mode")

'''

file = open("D:/Python/File Handling/files2.txt", "w")
content = input('Enter data to store in the file: ')
file.write(content)
print("Data saved!")

file.close()
