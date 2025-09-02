class Animal:
  def speak(self):
    print('animal is speaking')

class Dog(Animal):
  def __init__(self, name):
    self.name = name
  def bark(self):
    print(f'{self.name} barks')
    
dog1 = Dog('ramo')
dog1.speak()
dog1.bark()