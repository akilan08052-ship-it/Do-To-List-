list=[]
def add_task():
    count=int(input("Enter number of task to store in list:"))
    for i in range(count):
        task=input("Enter task to Add it in your list:")
        list.append(task)
def viewlist():
    if len(list)==0:
        print("====NO Tasks In the list====")
        return

    print("===Today Task Are===")
    for i,task in enumerate(list,start=1):
        print(f"{i} > {task}")
    return
def delete_task():
    viewlist()
    count=int(input("Enter task number to delete from the the list"))
    count-=1
    del list[count]
    print(f"Task number {count+1}  is deleted succesfully !!")
    

def main():
    while True:
        print("1.Add List")
        print("2.View List")
        print("3.Delete List")
        print("4.Exit")
        choice=input("Enter choice shown in menu:")

        if choice=="1":
            add_task()
        elif choice=="2":
            viewlist()
        elif choice=="3":
            delete_task()
        elif choice=="4":
            break
        else:
            print("Invalid Choice enter Corret ")

if __name__=="__main__":
    main()

