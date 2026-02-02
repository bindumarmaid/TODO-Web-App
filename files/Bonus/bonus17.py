import FreeSimpleGUI as sg
import zipfile

from files.Bonus.zip_creater import make_archive

files_lable = sg.Text("Selecet files to compress: ")
input_files = sg.Input()
choose_button_files = sg.FilesBrowse("Choose", key = "files")

folder_lable = sg.Text("Selcet folder to compress: ")
input_folder = sg.Input()
choose_button_folder = sg.FolderBrowse("Choose", key = "folder")

compress_button = sg.Button("Compress")
output_lable = sg.Text("", key="output")

window = sg.Window('File Compressor', layout= [[files_lable, input_files, choose_button_files], [folder_lable, input_folder, choose_button_folder], [compress_button, output_lable]], font= ("Helvetica 12 bold"))

while True:
    event, values = window.read()

    if event == sg.WIN_CLOSED:
        break

    if event == "Compress":

        files= values["files"].split(";")
        folder = values["folder"]
        make_archive(files, folder)
        window["output"].update(value= "File Compressed")



window.close()

