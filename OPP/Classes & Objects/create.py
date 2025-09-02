'''

Here car class is the template or structure

'''

#self refers to the specific object calling the method
'''
  In simple words self refers to the 
'''
class Car():
  def start(self):
    print('car is starting..')
  def stop(self):
    print("car is stopping...")

#here we are creating objects or instance of the class
car1 = Car()
car2 = Car()

car1.start()
car2.stop()
