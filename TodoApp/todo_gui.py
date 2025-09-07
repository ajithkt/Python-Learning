import FreeSimpleGUI as sg


text = sg.Text("Type in a to-do:")
todo_input = sg.Input(tooltip="Enter todo")
title = sg.Button("Add")

window = sg.Window('My To-DO App',[[text], [todo_input,title]]) #-> EACH ROW SHOW BE A LIST. IT'S A LIST OF LIST
#window = sg.Window('My To-DO App',[[text, todo_input, title]]) #-> ALL WILL BE IN A SINGLE ROW. LIST OF LIST
window.read()
print("Hello")
window.close()
