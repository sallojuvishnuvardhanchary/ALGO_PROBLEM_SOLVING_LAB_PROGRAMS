from abc import ABC, abstractmethod
class BankAccount(ABC):
  def __init__(self, holder, account_number, opening_balance):
    if not holder.strip():
      raise ValueError("Account holder is required")
    if opening_balance < 0:
      raise ValueError("Opening balance cannot be negative")
    self.holder = holder
    self.account_number = account_number
    self.__balance = opening_balance
  def check_balance(self):
    return self.__balance
  def deposit(self, amount):
    if amount <= 0:
      raise ValueError("Deposit must be positive")
    self.__balance += amount
    return self.__balance
  def _set_balance_after_withdrawal(self, amount):
    self.__balance -= amount
  def withdraw(self, amount):
    if amount <= 0:
      raise ValueError("Withdrawal must be positive")
    if self.__balance - amount < self.minimum_allowed_balance():
      raise ValueError("Withdrawal exceeds permitted limit")
    self._set_balance_after_withdrawal(amount)
    return self.__balance
  @abstractmethod
  def calculate_interest(self):
    pass
  @abstractmethod
  def minimum_allowed_balance(self):
    pass
  def display_details(self):
    print(f"{type(self).__name__}: {self.holder} | "
       f"{self.account_number} | Balance: {self.__balance:.2f}")
class SavingsAccount(BankAccount):
  MINIMUM_BALANCE = 1000
  INTEREST_RATE = 0.04
  def minimum_allowed_balance(self):
    return self.MINIMUM_BALANCE
  def calculate_interest(self):
    return self.check_balance() * self.INTEREST_RATE
class CurrentAccount(BankAccount):
  OVERDRAFT_LIMIT = 10000
  def minimum_allowed_balance(self):
    return -self.OVERDRAFT_LIMIT
  def calculate_interest(self):
    return 0.0
# Demo
savings = SavingsAccount("vishnu", "SB1001", 5000)
current = CurrentAccount("vardhan", "CA2001", 2000)
savings.deposit(1000)
savings.withdraw(2000)
current.withdraw(8000)
accounts = [savings, current]
for account in accounts:
  account.display_details()
  print("Interest:", account.calculate_interest())
# This will raise ValueError: savings balance would fall below Rs. 1,000
# savings.withdraw(5000)
