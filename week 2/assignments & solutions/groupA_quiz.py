import random

#welcomes the player and asks for thier name
name = input("================================\n Welcome to group A QUIZ CHALLENGE \n What is your name? ")

#stores each question in a variable
Q1 = "Which function prints text to the screen in Python?\n a) echo() \n b) print() \n c) display() \n d) write()" 
Q2 = " What is the result of type(3.14)? \n a) int \n b) str \n c) float \n d) decimal" 
Q3 = "Which symbol starts a single-line comment in Python? \n a) // \n b) # \n c) -- \n d) /*" 
Q4 = "What does len([1, 2, 3, 4]) return? \n a) 3 \n b) 4 \n c) 5 \n d) 10" 
Q5 = " Which keyword defines a function in Python? \n a) func \n b) function \n c) def \n d) define"
Q6 = "What is the output of 7 // 2? \n a) 3.5 \n b) 4 \n c) 3 \n d) 1" 
Q7 = "Which data type is immutable \n a) list \n b) dict \n c) set \n d) tuple"
Q8 = "What does 'hello'.upper() return? \n a) 'Hello' \n b) 'HELLO' \n c) 'hello' \n d) 'hELLO"

#A dictionary that stores the questions and their answers
answer = {Q1: "b", 
          Q2: "c",
          Q3: "b",
          Q4: "b",
          Q5: "c",
          Q6: "c",
          Q7: "d",
          Q8:"b"
          }
#A list that stores the variables holding the qustions
Questions = [ Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8 ]

#random.shuffle to ask a different question without reptition
random.shuffle(Questions)

points = 0  
count = 0
for question in Questions:
    while True:
        count += 1
        print(question)
        user_answer = input()
        if user_answer == answer[question]:
            points += 1
            print("correct you get", points, "points")
            break
        else:
            print("wrong try again")
            continue

print("\n GAME OVER!!! " "\n name ---", name, "\n final score ---", points, "\n number of attempts ---", count)


'''‌ We used a list to store all the questions for the random library to run through 
‌ We used a dictionary to store the question number, and the correct answers pair, and used and if statement to check if user_answer is the same as the one stored
‌ We used a while loop so when a user gets a question wrong it repeats the same question until the answer is right. 
‌ We used a for loop to go through every question in our list of questions 
‌ We imported random so it asks a different question every time, and random.shuffle() method to avoid repeating a question. 
‌ We did not use function in this because we only had one set of questions and do not require reusable sections'''