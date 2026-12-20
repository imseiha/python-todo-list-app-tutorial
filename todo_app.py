from datetime import datetime
import json

class Todolist: 

    def __init__(self):
        self.tasks = []
        self.filename = "tasks.json"
        self.load_task() #we use load task in this code to anstance when user use class
    def add_task(self, description):
        """Add new task""" #Doc string 
        task = { 
            'id': len(self.tasks) + 1,
            'description' : description,
            'completed' : False,
            'create_at' : datetime.now().strftime("%Y-%m-%d, %H-%M-%S")
        }
        self.tasks.append(task)
        self.save_task()
        print(f"Task '{description}' added succesfully...!")
    def view_task(self):
        """Display all task""" #Doc string
        print("\nYour To-Do list APP")
        #check if task not found
        if not self.tasks:
            print("\nTask not Found!")
            return
        
        print("-" * 50)
        for task in self.tasks:
            status = "✓" if task['completed'] else " "
            print(f"{task['id']}. [{status}] {task['description']}")
        print("-" * 50)
    def complete_task(self, task_id):
        """Mark a task as completed"""
        #concept of this def
        #1. loop through tasks property
        #2. check for task_id 
        #3. mark task['completed'] = True
        for task in self.tasks:
            if task['id'] == task_id:
                task['completed'] =True 
                self.save_task()
                print(f"Task {task_id} marked as completed.")
                return
        print(f"Task with ID {task_id} not found")
    def delete_task(self, task_id):
        """Delete a task"""
        #cocept how to delete task 
        #1. loop through tasks property
        #2. check for task_id
        #3. remove 
        for task in self.tasks:
            if task['id'] == task_id:
                self.tasks.remove(task)
                self.save_task()
                print(f"Task {task_id} has been delete!")
                return
        print(f"Task with ID {task_id} not found")
    def save_task(self):
        """save task to file"""
        with open(self.filename, 'w') as file:
             json.dump(self.tasks, file, indent=3) #note indent = ចុះបន្ទាត់
    def load_task(self):

        try:
            with open(self.filename, 'r') as file:
                 self.tasks = json.load(file)
        except FileNotFoundError:
            self.tasks = []
        return self.tasks
def main():

    todo = Todolist()

    while True:
          
          print("\n=== To-Do list Application ===")
          print("1. Add task")
          print("2. View task")
          print("3. Complete task")
          print("4. Delete task")
          print("5. Exit")

          choice = input("Enter choice (1-5): ")

          if choice == '1':
             description = input("Enter task description: ")
             todo.add_task(description=description)
          elif choice == '2':
             todo.view_task()
          elif choice == '3':
             try:
                  todo.view_task()
                  task_id = int(input("Enter task ID to mark as completed: "))
                  todo.complete_task(task_id=task_id)
             except: 
                  print("Invalid Fill! please input ID!")
          elif choice == '4':
             try:
                  todo.view_task()
                  task_id = int(input("Enter task ID to delete: "))
                  todo.delete_task(task_id=task_id)
             except:
                 print("Invalid Fill! please input ID!")
          elif choice == '5':
             print("Thanks you for using To-Do list Application")
             break
          else: 
             print("Invalid choice! please try again!")

if __name__ == "__main__":

     main()