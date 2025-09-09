import FreeSimpleGUI as sg
import functions1


text = sg.Text("Type in a to-do:")
todo_input = sg.Input(tooltip="Enter todo", key="todo")
title = sg.Button("Add")

window = sg.Window('My To-DO App',[[text],
                                   [todo_input,title]],
                                   font=("Helvetica",20))
while True:
    event, value = window.read()
    match event:
        case "Add":
            todos = functions1.get_todos()
            new_todo = value["todo"] + "\n"
            todos.append(new_todo)
            functions1.write_todos(todos)
        case sg.WIN_CLOSED:
            break
window.close()
