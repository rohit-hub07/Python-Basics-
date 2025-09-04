try:
  file = open("D:/rohit/Downloads/github-recovery-codes.txt")
  content = file.read()
  print(content)

except FileNotFoundError:
  print("File doesn't exist")  
finally:
  file.close()
  print('\n')
  print('File closed')