import FreeSimpleGUI as sg

input1 = sg.InputText(tooltip="Enter the todo")
add_button = sg.Button("Add")


window = sg.Window('My Todo App', layout = [[input1, add_button]])
window.read()
window.close()
