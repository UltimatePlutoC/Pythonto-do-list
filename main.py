#To-do list app using python
tasks=[]

def addTask(): # Function to add task
    task=input("Enter task to be added: ")
    tasks.append(task)
def deleteTask(): # Function to delete task
    listTask()
    try:
        taskd=int(input("Enter # of task to be deleted: "))
        if 0<=taskd-1<len(tasks):
            tasks.pop(taskd-1)
            print(f"Task #{taskd} has been deleted.")
        else:
            print("Invalid task number")
    except:
        print("Invalid choice")
def listTask(): # Display the tasks given
    if not tasks:
        print("List is empty.")
    else:
        for index, task in enumerate(tasks):
            print(f"#{index+1}. {task}")

if __name__=="__main__": # Executes if run as a script, and not run as a module.
    print("Welcome to the to-do-list application:")
    while(True):
        print("\nOptions: ")
        print("------------------")
        print("1. Add a task")
        print("2. Delete a t4ask")
        print("3. List all tasks")
        print("4. Exit")

        choice=int(input("Enter your choice"))  

        if choice==1:
            addTask()
        elif choice==2:
            deleteTask()
        elif choice==3:
            listTask()
        elif choice==4:
            break
        else:
            print("Invalid choice")
    print("Thank you for trying this application.")
