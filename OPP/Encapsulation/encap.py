class Bank:
  def __init__(self, acc, balance):
    self.acc = acc
    self.__balance = balance #private var
  def deposit(self, amount):
      self.__balance += amount
      print(f'Deposited amount {amount}')
  def getBalance(self):
     print(f'Balance is: {self.__balance}')    

cust1 = Bank(1, 100)
cust1.deposit(100)
cust1.getBalance()
print(cust1.acc)
# print(cust1.__balance)
 #can't access private var outside of the class 