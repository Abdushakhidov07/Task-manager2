from connection import create_table, create_task, show_task

while True:
    create_table()
    n = int(input("===Menu===\n1)Create task\n2)Viev Task\n0)Exit\nChouse one: "))
    match n:
        case 1:
            print("Create task!")
            title = input("Enter title your task: ")
            caption = input("Enter caption your task: ")
            status= create_task(title, caption)
            if status == True:
                print("Create task sucssecfull")
            else:
                print("Error in create")
                
        case 2:
            print("Your tasks!")
            tasks = show_task()
            if tasks:
                for task in tasks:
                    print(f"""
Task id: {task[0]}
Task title: {task[1]}
Task caption: {task[2]}    
Task created at: {task[3]}
Task status: {task[4]}       
                          """)
                    
                    
        case 0:
            print("Exit")
            break
        case _:
            print("Error in chouse operation")
        