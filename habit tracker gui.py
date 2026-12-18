from datetime import date, timedelta
import json

class HabitTracker():
    def __init__(self, username, password):
        self.username = username
        self.password = password
        self.habit_db = []
        print(f"welcome {username} to Hero Habit Tracker")

        try:
        #reads the json file into memory to work with
            with open("habitsdb.json", "r") as f:
                self.habit_db = json.load(f)
        except: #(FileNotFoundError, json.JSONDecodeError):
            self.habit_db = []
    
    #method that saves the changes in memory to the json file
    def save(self):
        with open("habitsdb.json", "w") as file:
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

#prints all the habits in the database
    def display_habit(self):
        with open("habitsdb.json", "r") as file:
            habits_saved = json.load(file)
        print(habits_saved)

#marks date a habit was done
    def habit_checks(self):
        today = date.today().isoformat()
        print(today)
        for h in self.habit_db:
            if today in h["completed days"]:
                continue
            else:
                print(f"Did you {h["habit"]} today? ")
                status = input("enter yes or no".strip().lower())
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

new_habit = {}

import tkinter as tk

root = tk.Tk()
root.title("Hero Habit Tracker")
root.geometry("500x500")
#root.configure(bg="blue")
root.grid_columnconfigure(1, weight=1)

with open("habitdb", "r") as file:
    habit_db = json.dump("habitdb", file, indent=2)
for h, row in enumerate(habit_db):
    name = h["habit"]
    label = tk.Label(root, text=name)
    label.grid(sticky="w", row=row, column=0)
