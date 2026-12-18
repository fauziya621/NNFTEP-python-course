from datetime import date, timedelta
import json

class HabitTracker():
    def __init__(self, username, password):
        self.username = username
        self.password = password
        self.habit_db = []
        print("~"* 70 + f"\n                       Welcome to Hero Habit Tracker \n" + "~"*70)

        try:
        #reads the json file into memory to work with
            with open("habitsdatabase.json", "r") as f:
                self.habit_db = json.load(f)
        except: #(FileNotFoundError, json.JSONDecodeError):
            self.habit_db = []
        print("                     You have ", len(self.habit_db), "habits saved \n", "-"*70)
    #method that saves the changes in memory to the json file
    def save(self):
        with open("habitsdatabase.json", "w") as file:
            json.dump(self.habit_db, file, indent=1)
    
    #method that adds a habit
    def add_habit(self):
        new_habit = {
                "habit" : input("what habit do you want to add "),
                "description" : input("decribe the habit to add "),
                "frequency" : input("how often: daily, weekly or monthly? "),
                "date started" : date.today().isoformat(),
                "completed days" : []
        }

        self.habit_db.append(new_habit)
        self.save()

#prints all the habits in the database on CLI
    def display_habit(self):
        with open("habitsdatabase.json", "r") as file:
            habits_saved = json.load(file)
        print("=== HABITS", " "*12, "CHECKS")
        for h in habits_saved:
            if date.today().isoformat() in h["completed days"]:
                print("===", h["habit"], " "*10, "checked")
            else:
                print("===", h["habit"], " "*10, "unchecked")

#marks date a habit was done for CLI
    def habit_checks(self):
        today = date.today().isoformat()
        print(today)
        for h in self.habit_db:
            if today in h["completed days"]:
                continue
            else:
                print(f"Did you {h["habit"]} today? ")
                status = input("enter yes or no  -  ".strip().lower())
                if status == "yes":
                    h["completed days"].append(today)
                elif status == "no":
                    pass
                else:
                    print("only \"yes\" or \"no\" is accepted as input")
        self.save()

    def streak(self):
        today = date.today()
        for h in self.habit_db:
            count = 0
            d = today
            while d.isoformat() in h["completed days"]:
                count += 1
                d -= timedelta(days=1)
            print(f"{h['habit']}: {count}-day streak")

myhabit = HabitTracker("john", "4321")

while True:
    print("\n what would you like to do today: \n 1) mark a habit done \n 2) view habits \n 3) view streak \n 4) add habit \n 5)exit")
    choice = input()
    if choice == "5":
        break
    elif choice == "1":
        myhabit.habit_checks()
    elif choice == "2":
        myhabit.display_habit()
    elif choice == "3":
        myhabit.streak()
    elif choice == "4":
        myhabit.add_habit()
    else:
        print("please pick and option from the menu above")
    


new_habit = {}
#myhabit.add_habit()
#myhabit.habit_checks()
#myhabit.streak()