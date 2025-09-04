try:
  num1 = int(input("Enter number 1: "))
  num2 = int(input("Enter number 2: "))
  try:
    result = num1 / num2
    print(f"res: {result}")
  except ZeroDivisionError:
    print('You can not devide with zero')
except ValueError:
  print("You must provide valid input")    
