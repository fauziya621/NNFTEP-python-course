class BankAccount:
   def __init__(self, name, balance):
       self.name = name
       self.balance = balance
       self.transaction = []
   def check_balance(self):
       print(f"=========== Hello {self.name}, your balance is {self.balance}")

   def deposit(self, amount):
       if amount > 0:
          self.balance += amount
          print(f"\n========== {amount} deposited successfuly, your balance is now {self.balance}")
          self.transaction.append(f"deposit: {amount}")
       else:
           print("invalid deposit amount")

   def withdraw(self, amount):
       if amount > 0 and amount <= self.balance:
          self.balance -= amount
          print(f"\n========== {amount} withdrawn successfuly, your remaining balance is {self.balance}")
          self.transaction.append(f"withdrawal: {amount}")
       else:
           print("invalid withdraw amount")
   def transaction_history(self):
       for transs in self.transaction:
           print("'" * 10,  "TRANSACTION HISTORY", "'" * 10, transs)

account1 = BankAccount("John", 40000)
account2 = BankAccount("mary", 2000)

print("''''''''''''''''''''''''''''''''''''''''''''''\n         WELCOME To Group A Bank LTD\n''''''''''''''''''''''''''''''''''''''''''''''")

account = {
   "john323" : account1,
   "mary64" : account2
}


while True:
    username = input("enter your username: ").strip().lower()
    try:
        current_account = account[username]
        print(f"welcome {username}")
    except KeyError:
        print("account not found, make sure you spell your username correctly")
        break

    while True:
        print()
        
        choice = input("pick what you'd like to do from the options \n 1.Check balance \n 2.Deposit \n 3.withdraw \n 4.Exit \n")

        if choice == "4":
            print("\n======== thank you for using Group A bank LMT\n")
            break
        elif choice == "1":
            current_account.check_balance()
        elif choice == "2":
            current_account.deposit(float(input("how much do you want to deposit ")))
        elif choice == "3":
            current_account.withdraw(float((input("how much do you want to withdraw "))))
        elif choice == "5":
            current_account.transaction_history()
        else:
            print("invalid input, please pick a number from the menu")
    break 