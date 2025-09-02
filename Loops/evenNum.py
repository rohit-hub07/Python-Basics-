num = int(input("Enter a number\n"))

if num == 0:
  print("Zero is neither even nor odd")
elif num % 2 == 0:
  print(f'{num} is even')
else:
  print(f'{num} is odd')  