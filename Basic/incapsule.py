class Account:
  def __init__(self, bal, acc):
    self.account_no = acc
    self.balance = bal

  def debit(self, amount):
    self.balance -= amount
    print("Rs.", amount, "has been debited")  
    print("Total balance = ", self.get_balance())

  
  def credit(self, amount):
    self.balance += amount
    print("Rs.", amount, "has been credited")
    print("Total balance = ", self.get_balance())

  def get_balance(self):
    return self.balance

acc1 = Account(20000, 992305)
acc1.debit(1000)
acc1.credit(5000)