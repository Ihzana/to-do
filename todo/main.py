def todo():
    task=[]
    while True:
        print("\n===TO DO LIST===")
        print("1.ADD A NEW TASK")
        print("2.SHOW TASKS")
        print("3.DELETE A TASK")
        print("4.EXIT")
        try:
            opt=int(input("select an option "))
        except:
            print("invalid choice")
            continue
        if opt==1:
            add=input("Enter a task ")
            task.append({"task":add,"status":"pending"})
            print("Task updated")    
        elif opt==2:
            if(len(task)==0):
                print("list is empty")
            else:
                print("Your to do list ....")
                for i,r in enumerate(task,1):
                    print(i,"-",r["task"],"-",r["status"])
        elif opt==3:
            if len(task)==0:
                print("no task exists")
            else:
                dele=int(input("enter which task is done"))-1
                if 0 <= dele < len(task):
                    task.pop(dele)
                    print("task deleted sucessfully\n")
                else:
                    print("invalid number")
        elif opt==4:
            print("DONE")
            exit()
        else:
            print("choose a valid option")
todo()
