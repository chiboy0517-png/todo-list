import uuid

tasks =[]

def main():
    

    while True:
        found = False
        print("1: add task")
        print("2: show all task")
        print("3: delete the task")
        print("4: quit")
        option = input("please choose the option: ")

        #ask what task the user will want to save
        if option == "1":   
            id, name, description, priority = asking()
            print(making_task(id, name, description, priority))

         #print out all the task
        elif option == "2":    
            if len(tasks) == 0:
                print("there is nothing in the list!\n")
            else:
                for user in tasks:
                    print(f"{user['id']} {user['name']}\n")

        #delete the task user don't want
        elif option == "3":     
            if len(tasks) == 0:
                print("you have not add any task yet!\n")
                continue
            else:
                for user in tasks:
                    print(f"{user['id']}: {user['name']}")
            while True:
                try:
                    delete_task = uuid.UUID(input("what task you want to delete: "))
                    for user in tasks:
                        if user["id"] == delete_task:
                            found = True
                            tasks.remove(user)
                            print(f"the {user['name']} has been deleted!\n")
                            break
                        else:
                            continue
                    if found == False:
                            print("there have no such ID!")
                            continue
                    break
                except ValueError:
                    print("type the UUID correctly!")
                    continue


        #quit the code
        elif option == "4":     
            break
        else:
            print("only type 1~4")


#asking users "name", "description", "priority"
def asking():   
    level_of_priority = ["High", "Medium", "Low"]
    id = uuid.uuid4()

    name = input("what is the task name: ")
    description = input("what is the task description: ")
    while True:
        priority = input("what is the priority: ").capitalize()
        if priority not in level_of_priority:
            print("you must type 'High' or 'Medium' or 'Low'!\n")
            continue
        else:
            break

    return id, name, description, priority


#make the task into a dict inside the list
def making_task(id, name, description, priority):    
    task = {
        "id": id,
        "name": name,
        "description": description,
        "priority": priority,
    }

    #save the task into tasks list
    tasks.append(task)
    return task


if __name__ == "__main__":
    main()