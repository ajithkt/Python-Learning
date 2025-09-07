#TODO List code
#from functions1 import get_todos, write_todos
import functions1   #--> Importing the local module
import time  # --> Importing the standard module

now = time.strftime('%b %d, %Y %H:%M:%S' )
print("It is,", now)

while True:
    user_action = input("Type add, show, edit, complete or exit: ")
    user_action = user_action.strip()

    if user_action.startswith("add"):
        # file = open("todos.txt", "r")
        # todos=file.readlines()
        # file.close()

        todos = functions1.get_todos()

        todo=user_action[4:]
        todos.append(todo + "\n")

        # file = open("todos.txt", 'w')
        # file.writelines(todos)
        # file.close()

        functions1.write_todos(todos)


        todos.append(todo)
    elif user_action.startswith("show"):
        # file = open("todos.txt", "r")
        # todos = file.readlines()
        # file.close()

        todos = functions1.get_todos()

        #Traditional for loop for stripping the /n character from list
        # new_todos = []
        # for todo in todos:
        #     new_todo = todo.strip('\n')
        #     new_todos.append(new_todo)

        #List comprehensions for stripping the /n character from list
        new_todos = [todo.strip('\n') for todo in todos]   #--> List comprehensions

        for index, items in enumerate(new_todos):
                   #item = item.strip('\n')
                   items=items.title()
                   #print(index,"-" ,items)
                   print(f"{index + 1}. {items}") #--> f strings to format the output anyway we want.
    elif user_action.startswith("edit"):
        try:
            number = int(user_action[5:])
            number = number -1

            todos = functions1.get_todos()

            new_todo = input("Enter the new todo item to be updated: ")
            todos[number] = new_todo + '\n'

            functions1.write_todos(todos)
        except ValueError:
            print("Command is Invalid")
            continue
    elif user_action.startswith("complete"):
        try:
            number = int(user_action[9:])

            todos = functions1.get_todos()

            index = number - 1
            todo_to_be_removed = todos[index].strip("\n")
            todos.pop(number - 1)    #--> Remove a element based on the index.

            functions1.write_todos(todos)

            message = f"Todo {todo_to_be_removed} is removed from the list"
            print(message)
        except IndexError:
            print("No such todo task or number")
            continue
    elif user_action.startswith("exit"):
        break
    else:
        print("Command is not valid")
print("Bye!!")