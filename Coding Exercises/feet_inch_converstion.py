import FreeSimpleGUI as sg
from feet_inch_converstion_backend import feet_inch_to_meters

label1 = sg.Text("Enter feet:")
feet_input = sg.Input(key="feet")

label2 = sg.Text("Enter inches:")
inches_input = sg.Input(key="inches")

convert_button = sg.Button("Convert")

output = sg.Text("", key="output", text_color="red")

window = sg.Window("Convertor",[[label1,feet_input],[label2,inches_input],[convert_button,output]])
while True:
    events,values = window.read()
    if events == None:
        break
    print(values)
    feet_to_pass = float(values["feet"])
    inches_to_pass = float(values["inches"])
    output = feet_inch_to_meters(feet_to_pass,inches_to_pass)
    window["output"].update(f"Meters is {output}")
window.close()