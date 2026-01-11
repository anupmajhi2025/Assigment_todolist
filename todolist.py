import sys
from datetime import datetime
class Task:
    def __init__(self, task_title):
        self.task_title = task_title
        self.task_completed = False
        self.task_created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.task_completd_at = None
        
    def mark_task_completed(self):
        self.task_completed = True
        self.task_completd_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    def __str__(self):
        status = "✓" if self.task_completed else "✗"
        return f"[{status}] {self.task_title} Task Created at {self.task_created_at} & Task completed at {self.task_completd_at}"

class ToDoList:
    def __init__(self):
        self.tasks = []
    
    def add_task(self, task_name):
        task = Task(task_name) # creating task and stroing into a list as an object
        self.tasks.append(task)
        print("Task Added Successfully !!")
    
    def view_all_task(self):
        if not self.tasks:
            print("No Task Avaialable !!")
            return 
            
        for index, task in enumerate(self.tasks, start=1): #1, 2,3... task number
            print(f"{index}. {task}")
    
    def complete_task(self, task_number):
        try:
            self.tasks[task_number - 1].mark_task_completed()
            print("Task is marked as completed !!")
        except IndexError:
            print("Task number not found or Invalid Task !!")
    
    def delete_task(self, task_number):
        try:
            popped_item = self.tasks.pop(task_number - 1)
            print(f"Deleted task is {popped_item.task_title}")
        except IndexError:
            print("Invalid task, can't delete")

def main():
    todo = ToDoList() # Creating empty list to store tasks which will be created later 
  
    while True:
        print("\n**************** Welcome to To Do List Menu ****************")
        print("1. Add a new task")
        print("2. View all the tasks")
        print("3. Mark a task completed using task number")
        print("4. Delete a task")
        print("5. Exit the menu")
    
        choice = int(input("\nEnter your from from above (1, 2, 3, 4 & 5) : "))
        print("")
        
        if choice == 1:
            task_title = input("Enter the task title : ")
            todo.add_task(task_title)
            
        elif choice == 2:
            todo.view_all_task()
            
        elif choice == 3:
            task_number = int(input("Enter your task number to mark it complete: "))
            todo.complete_task(task_number)
            
        elif choice == 4:
            task_number = int(input("Enter your task number to mark it complete: "))
            todo.delete_task(task_number)
            
        elif choice == 5:
            print("Goodbye !!")
            sys.exit(0)
        else:
            print("Invalid Choice, Please choose a correct option from the above menu !!")
    
if __name__ == "__main__":
    main()
       

        
    
        