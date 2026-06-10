numlist = []

def add():

    name = input("enter name:")
    number = input("enter number:")
    contact = {
        "name": name,
        "number": number
    }
    numlist.append(contact)
    print("contact saved!")

def update():

        name=input("enter name to update: ")
        for contact in numlist:
            if contact["name"] == name:
                contact["number"] = input("enter new number: ")
                print("contact update!")
                return
        print("contact not found!")

def delete():
    name = input("enter name to delete:")
    for contact in numlist:
        if contact["name"]== name:
            numlist.remove(contact)
            print("contact deleted!")
            return
    print("contact not found!")

def menu():

     print("""
1. add
2. update
3. delete
4. view
5. exit
""")
     
def view():
    print(numlist) 

def askuser():
    choice = input("enter choice:")
    return choice

while True:
    menu()

    choice = input("enter choice:")

    match choice:
        case '1':
            add()
        case '2':
            update()
        case '3':
            delete()
        case '4':
            view()
        case '5':
            print("program closed")
            break
        case _:
            print("invalied choice")               

                      

