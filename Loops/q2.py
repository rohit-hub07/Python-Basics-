start = int(input("Enter a start = "))
stop = int(input("Enter a stop = "))


if(start < stop):
  skip = int(input("Enter a skip = "))
  for i in range(start,stop):
    if(i == skip):
      continue
    else:
      print(f'number is {i}')
else:
  print(f'Start {start} must be smaller than stop{stop}')  
