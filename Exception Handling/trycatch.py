try:
  num = int(input('Enter number: '))
  result = 10 / num
  print(f'result: {result}')

except ZeroDivisionError:
  print("Can't devide by zero")
  
finally:
  print('Program end')