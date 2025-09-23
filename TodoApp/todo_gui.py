# exit() function stops the program completely
# break statements just breaks the loop only.

import FreeSimpleGUI as sg
import functions1
import time
import os

if not os.path.exists("todos.txt"):
    with open("todos.txt", "w") as file:
        pass

sg.theme("DarkGrey13")
clock = sg.Text("", key='clock')
text = sg.Text("Type in a to-do:")
todo_input = sg.Input(tooltip="Enter todo", key="todo")
title = sg.Button("Add")

list_items = sg.Listbox(values=functions1.get_todos(), key="todos",
                        enable_events=True, size=(50,10))

edit_button = sg.Button("Edit")
complete_button = sg.Button("Complete")
exit_button = sg.Button("Exit")

window = sg.Window('My To-DO App',[[clock],
                                   [text],
                                   [todo_input,title],
                                   [list_items,edit_button,complete_button],
                                   [exit_button]],
                                   font=("Helvetica",20))
while True:
    event, values = window.read(timeout=300)
    if event == sg.WIN_CLOSED:  # Always check for window closure
        break  # Exit the event loop
    else:
        window["clock"].update(value=time.strftime('%b %d, %Y %H:%M:%S'))
        match event:
            case "Add":
                todos = functions1.get_todos()
                new_todo = values["todo"] + "\n"
                todos.append(new_todo)
                functions1.write_todos(todos)
                window["todos"].update(values=todos)
            case "Edit":
                try:
                    todo_to_be_edited=values["todos"][0]
                    new_todo=values["todo"]
                    todos = functions1.get_todos()
                    index = todos.index(todo_to_be_edited)
                    todos[index] = new_todo + "\n"
                    functions1.write_todos(todos)
                    window["todos"].update(values=todos)
                except IndexError:
                    sg.popup("Please select an item", font=("Helvetica",20))
            case "Complete":
                try:
                    todo_to_be_completed = values["todos"][0]
                    todos = functions1.get_todos()
                    todos.remove(todo_to_be_completed)
                    functions1.write_todos(todos)
                    window["todos"].update(values=todos)
                    window["todo"].update(value="")
                except IndexError:
                    sg.popup("Please select an item", font=("Helvetica",20))
            case "Exit":
                break
            case "todos":
                window["todo"].update(value=values["todos"][0])
window.close()
