import FreeSimpleGUI as sg

label1 = sg.Text("Enter feet:")
feet_input = sg.Input()

label2 = sg.Text("Enter inches:")
inches_input = sg.Input()

convert_button = sg.Button("Convert")

window = sg.Window("Convertor",[[label1,feet_input],[label2,inches_input],[convert_button]])
window.read()
window.close()