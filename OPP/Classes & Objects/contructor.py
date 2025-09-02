'''

 You have to pass arguments if your constructor has arguments

'''

class Car():
  def __init__(self, branch, name):
    self.branch = branch
    self.name = name

car1 = Car('India', "kawasaki")
print(car1.name)


class Car2():
  def __init__(self):
    print('Hi random')

car1 = Car2()
