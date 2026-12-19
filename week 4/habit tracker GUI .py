from datetime import date, timedelta
import json

class HabitTracker():
    import tkinter as tk
    def __init__(self, username, password):
        self.username = username
        self.password = password
        self.habit_db = []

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
    
    #method that adds a habit only needed for CLI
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

#prints all the habits in the database for CLI
    def display_habit(self):
            with open("habitsdb.json", "r") as file:
                habits_saved = json.load(file)
            print("=== HABITS", " "*12, "CHECKS")
            for h in habits_saved:
                if date.today().isoformat() in h["completed days"]:
                    print("===", h["habit"], " "*10, "checked")
                else:
                    print("===", h["habit"], " "*10, "unchecked")

#marks date a habit was done for the GUI
    def habit_checks(self, h, checked):
        today = date.today().isoformat()
        if checked:
            if today not in h["completed days"]:
                h["completed days"].append(today)
        else:
            if today in h["completed days"]:
                h["completed days"].remove(today)
        self.save()


    def build_gui(self):
        import tkinter as tk

        def add_habit():
            new_habit = {
                "habit" : habit_entry.get(),
                "description" : description_entry.get(),
                "frequency" : frequency_entry.get(),
                "date started" : date.today().isoformat(),
                "completed days" : []
            }

            self.habit_db.append(new_habit)
            self.save()

            home_frame.tkraise()

            habit_entry.delete(0, tk.END)
            description_entry.delete(0, tk.END)
            frequency_entry.delete(0, tk.END)

        root = tk.Tk() # declare root as primary window
        root.grid_columnconfigure(1, weight=1)
        root.resizable(False, False)

        #declare other frames (secondary windows)
        home_frame = tk.Frame(root, bg="light blue")
        home_frame.grid(row=0, column=0, sticky="nsew")
        home_frame.grid_columnconfigure(1, weight=1)
        
        tk.Label(home_frame, text="Welcome to HERO Habit Tracker", font=("Arial", 20, "bold"), bg="light blue").grid(sticky="w", padx=10, pady=10, row=0)
        tk.Label(home_frame, text="Habits", font=("Arial", 17, "bold"), bg="light blue", fg="red").grid(sticky="w", padx=10, row=1)

        for row, h in enumerate(self.habit_db, start=4):
            label = tk.Label(home_frame, text=h["habit"], bg="light blue", font=(15),)
            label.grid(sticky="w", padx=20, column=0, row=row)

            var = tk.BooleanVar(value=date.today().isoformat() in h["completed days"])

            check = tk.Checkbutton(
                home_frame,
                variable=var,
                command=lambda h=h, v=var: self.habit_checks(h, v.get()), bg="light blue"
            )
            check.grid(sticky="e", row=row, column=1, padx=20)

        #delares a second frame
        add_frame = tk.Frame(root, bg="indigo")
        add_frame.grid(row=0, column=0, sticky="nsew")
        add_frame.grid_columnconfigure(1, weight=1)

        tk.Label(add_frame, text="Habit:",bg="indigo", fg="white", font=("", 15)).grid(row=5,sticky="w", padx=21)
        habit_entry = tk.Entry(add_frame, width=50)
        habit_entry.grid(row=5, column=0)

        tk.Label(add_frame, text="Description:",bg="indigo", fg="white", font=("", 15)).grid(row=7, padx=18, sticky="w")
        description_entry = tk.Entry(add_frame, width=50)
        description_entry.grid(row=7, padx=135,)

        tk.Label(add_frame, text="Frequency: ",bg="indigo", fg="white", font=("", 15)).grid(row=9, padx=18, sticky="w")
        frequency_entry = tk.Entry(add_frame, width=50)
        frequency_entry.grid(row=9)


        #declaring a frame
        streak_frame = tk.Frame(root, bg="light blue")
        streak_frame.grid(row=0, column=0, sticky="nsew")
        tk.Label(streak_frame, )
        with open("habitsdb.json", "r") as file:
            habit_db = json.load(file)
        today = date.today()
        for row, h in enumerate(habit_db,start=2):
            count = 0
            d = today
            while d.isoformat() in h["completed days"]:
                count += 1
                d -= timedelta(days=1)
            tk.Label(streak_frame, text=f"{h['habit']}: {count} - day streak", font=("Arial", 12), bg="light blue").grid(row=row, padx=70, pady=5)

        
        #navigation buttons between frames
        tk.Button(add_frame, text="Save", bg="purple", fg="white", command=add_habit, padx=10, pady=8).grid(column=1, sticky="e", padx=50, pady=30)
        tk.Button(add_frame, text="back", bg="purple", fg="white", command=home_frame.tkraise, pady=8, padx=10).grid(column=0, row=1, sticky="w", padx=21, pady=30)
        tk.Button(home_frame, text="Add Habit", bg="blue", fg="white", command=add_frame.tkraise, font=("", 12)).grid(column=1, sticky="e", padx=70, pady=3)
        tk.Button(home_frame, text="view streak", bg="blue", fg="white", command=streak_frame.tkraise, pady=3, padx=3, font=("", 13)).grid(column=0, sticky="w", padx=70, pady=3)
        tk.Button(streak_frame, text="back", bg="blue", fg="white", command=home_frame.tkraise, pady=8, padx=10).grid(column=0, row=0, sticky="w", padx=10, pady=30)

        
        #declares frist frame to show
        home_frame.tkraise()
        root.mainloop()


new_habit = {}

myhabit = HabitTracker("john", "4321")
myhabit.build_gui()