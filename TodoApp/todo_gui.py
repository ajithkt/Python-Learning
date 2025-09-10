import FreeSimpleGUI as sg
import functions1


text = sg.Text("Type in a to-do:")
todo_input = sg.Input(tooltip="Enter todo", key="todo")
title = sg.Button("Add")

list_items = sg.Listbox(values=functions1.get_todos(), key="todos",
                        enable_events=True, size=(40,10))

edit_button = sg.Button("Edit")

window = sg.Window('My To-DO App',[[text],
                                   [todo_input,title],
                                   [list_items,edit_button]],
                                   font=("Helvetica",20))
while True:
    event, values = window.read()
    print(event)
    print(values)
    match event:
        case "Add":
            todos = functions1.get_todos()
            new_todo = values["todo"] + "\n"
            todos.append(new_todo)
            functions1.write_todos(todos)
            window["todos"].update(values=todos)
        case "Edit":
            todo_to_be_edited=values["todos"][0]
            new_todo=values["todo"] + "\n"

            todos = functions1.get_todos()
            index = todos.index(todo_to_be_edited)
            todos[index] = new_todo
            functions1.write_todos(todos)
            window["todos"].update(values=todos)
        case "todos":
            window["todo"].update(value=values["todos"][0])
        case sg.WIN_CLOSED:
            break
window.close()
