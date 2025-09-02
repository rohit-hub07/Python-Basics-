class Bird():
  def sound(self):
    print("Birds make sounds")

class Crow(Bird):
  def sound(self):
    print('Crows says "caa caa"')

class Parrot(Bird):
  def sound(self, name):
    # self.name = name
    print(f'Parrot sounds squawk {name}')

bird = Bird()
bird.sound()

crow = Crow()
crow.sound()

parrot = Parrot()
parrot.sound('rohit')