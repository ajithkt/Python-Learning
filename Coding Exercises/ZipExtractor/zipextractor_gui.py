import FreeSimpleGUI as sg
from zipextractor_backend import zip_extractor

sg.theme("Black")
label1 = sg.Text("Provide Zip file")
input1 = sg.Input(" ")
zip_choose = sg.FilesBrowse(key='zip_choose')

label2 = sg.Text("Destination Directory")
input2 = sg.Input(" ")
dir_choose = sg.FolderBrowse(key="dir_choose")

extract_button =sg.Button("Extract")
result_text = sg.Text("",text_color="Green", key="result")

window = sg.Window('Zip Extractor',[[label1,input1,zip_choose],
                   [label2,input2,dir_choose],
                    [extract_button, result_text]])
while True:
    event, value = window.read()
    zip_file = value['zip_choose']
    dest_dir = value['dir_choose']
    zip_extractor(zip_file, dest_dir)
    window['result'].update("Extract Completed.")

window.close()