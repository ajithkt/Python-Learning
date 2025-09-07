import FreeSimpleGUI as sg

title1 = sg.Text("Select files to compress")
input1 = sg.Input()
file_browser = sg.FilesBrowse("Choose")

title2 = sg.Text("Select the destination folder")
input2 = sg.Input()
directory_browser = sg.FolderBrowse("Choose")

compress_button = sg.Button("Compress")

window = sg.Window("File Zipper",[[title1,input1,file_browser],
                                             [title2,input2,directory_browser],
                                             [compress_button]])
window.read()
window.close()