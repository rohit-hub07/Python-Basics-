#yield keyword

def count(num):
  while num > 0:
    yield num
    num -= 1

for number in count(5):
  print(number)   