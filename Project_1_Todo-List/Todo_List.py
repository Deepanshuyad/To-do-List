import os
import sqlite3

DB_PATH = os.path.join(os.path.dirname(__file__), 'todo.db')
conn = sqlite3.connect(DB_PATH)
c = conn.cursor()

c.execute('''CREATE TABLE IF NOT EXISTS tasks
             (id INTEGER PRIMARY KEY AUTOINCREMENT, task TEXT)''')
conn.commit()

def main():
    while True:
        print("TO DO LIST:- \n")
        print("1. Add Tasks")
        print("2. View Tasks")
        print("3. Exit")

        try:
            action=int(input("Enter your preferred action: \t"))
        except ValueError:
            print("Please enter a valid number for the action.")
            continue
        
        if action==1:
            task=input("Add a new task:  ")
            c.execute("INSERT INTO tasks (task) VALUES (?)", (task,))
            conn.commit()
            print("New task successfully added....")
        
        elif action==2:
            c.execute("SELECT * FROM tasks")
            tasks = c.fetchall()
            print("The tasks in your list are: \n")
            for index, (id, task) in enumerate(tasks, start=1):
                print(f"{id}. {task}")
            print("List printed...")
        

        elif action==3:
            print("Process Termintated...")
            break


        else:
            print("Please Enter a Valid Operation......")

if __name__=="__main__":
    main()