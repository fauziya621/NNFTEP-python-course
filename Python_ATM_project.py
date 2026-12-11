class BankAccount:
   def __init__(self, name, balance):
       self.name = name
       self.balance = balance
   def check_balance(self):
       print(f"Hello {self.name}, your balance is {self.balance}")

   def deposit(self, amount):
       if amount > 0:
          self.balance += amount
          print(f"========== {amount} deposited successfuly, your balance is now {self.balance}")

   def withdraw(self, amount):
       if amount > 0 and amount <= self.balance:
          self.balance -= amount
          print(f"========== {amount} withdrawn successfuly, your balance is now {self.balance}")


account1 = BankAccount("John", 40000)
account2 = BankAccount("mary", 2000)

print("WELCOME To Group A Bank LTD")

account = {
   "john323" : account1,
   "mary64" : account2
}


while True:
    username = input("enter your username: ").strip().lower()
    try:
        current_account = account[username]
    except KeyError:
        print("account not found, make sure you spell your username correctly")
        break

    while True:
        print()
        print(f"welcome {username}")
        choice = input("pick what you'd like to do from the options \n 1.Check balance \n 2.Deposit \n 3.withdraw \n 4.Exit ")

        if choice == "4":
            break
        elif choice == "1":
            current_account.check_balance()
        elif choice == "2":
            current_account.deposit(float(input("how much do you want to deposit")))
        elif choice == "3":
            current_account.withdraw(float((input("how much do you want to withdraw "))))
        else:
            print("invalid input, please pick a number from the menu")