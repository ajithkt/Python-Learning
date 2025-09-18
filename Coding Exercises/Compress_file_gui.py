import FreeSimpleGUI as sg
from Compress_file_gui_backend import compress_files_to_zip

title1 = sg.Text("Select files to compress")
input1 = sg.Input()
file_browser = sg.FilesBrowse("Choose", key="files")

title2 = sg.Text("Select the destination folder")
input2 = sg.Input()
directory_browser = sg.FolderBrowse("Choose", key="folder")

compress_button = sg.Button("Compress")
final_output = sg.Text("", key="status", text_color="red")

window = sg.Window("File Zipper",[[title1,input1,file_browser],
                                             [title2,input2,directory_browser],
                                             [compress_button, final_output]])
while True:
    events, values = window.read()
    filepaths = values['files'].split(";")
    print(filepaths)
    directory = values["folder"]
    print(directory)
    compress_files_to_zip(filepaths,directory)
    window["status"].update("Compress Completed!!!")
window.close()