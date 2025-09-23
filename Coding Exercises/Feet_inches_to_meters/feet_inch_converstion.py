from idlelib.configdialog import is_int

import FreeSimpleGUI as sg
from feet_inch_converstion_backend import feet_inch_to_meters

sg.theme("Black")
label1 = sg.Text("Enter feet:")
feet_input = sg.Input(key="feet")

label2 = sg.Text("Enter inches:")
inches_input = sg.Input(key="inches")

convert_button = sg.Button("Convert")
exit_button = sg.Button("Exit")
output = sg.Text("", key="output", text_color="white")


window = sg.Window("Convertor",[[label1,feet_input],[label2,inches_input],[convert_button,exit_button,output]])
while True:
    events,values = window.read()

    print(events)
    match events:
        case "Convert":
            try:
                feet_to_pass = int(values["feet"])
                inches_to_pass = int(values["inches"])
                output = feet_inch_to_meters(feet_to_pass, inches_to_pass)
                window["output"].update(f"Meters is {output}")
            except ValueError:
                sg.popup("Input Error: Provide an integer")
        case "Exit":
            break
        case sg.WIN_CLOSED:
            break
    print(values)

window.close()