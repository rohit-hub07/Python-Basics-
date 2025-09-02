'''
always use double(_) before and after def if you want to create a constructor

make sure that the parameter name doesn't matches any of your method names because if they do then there will be conflicts

'''

class Character:
  def __init__(self,name, health, attack):
      self.name = name 
      self.health = health
      self.attack = attack
  def attack_morron(self):
      print(f'{self.name} attacked {self.health} {self.attack}')

# print(type(Character))
war = Character('rohit',100,50)
war.attack_morron()