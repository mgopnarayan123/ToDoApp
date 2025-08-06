
def task():
    # empty list
    tasks=[]

    print("-------------Task Management System-----------------")
    total_task=int(input("Enter How Many task you want to add="))
    for i in range(1,total_task+1):
        task_name=input(f"Enter task {i}=")
        tasks.append(task_name)

    print(f"Today's tasks are{tasks}")

    while True:
        operation=int(input("Enter 1-Add\n2-Update\n3-Delete\n4-View\n5-Exit/Stop/"))
        if operation == 1:
            add=input("Enter Task you want to add=")
            tasks.append(add)
            print(f"Task {add} has been Successfully Added ")
        elif operation == 2:
            updated_val=input("Enter the task name you want to update=")
            if updated_val in tasks:
                up=input("Enter new task =")
                ind=tasks.index(updated_val)
                tasks[ind]=up
                print(f"Updated Task {up}")
        
        elif operation == 3:
            del_val=input("Enter the task you want to delete=")
            if del_val in tasks:
                ind=tasks.index(del_val)
                del tasks[ind]
                print(f"Task {del_val} has been Deleted")
        
        elif operation == 4:
            print(f"Tasks={tasks}")

        elif operation == 5:
            print("Closing The Application")
            break
        else:
            print("Invalid Input")



task()