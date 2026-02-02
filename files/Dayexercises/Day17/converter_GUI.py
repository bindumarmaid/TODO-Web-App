import FreeSimpleGUI as sg
import converter_functions

lable1 = sg.Text("Enter feet: ")
input1 = sg.Input(tooltip= "Enter the feet", key="feet")
lable2 = sg.Text("Enter inches: ")
input2 = sg.Input(tooltip= "Enter the inches", key="inches")
button1 = sg.Button("Convert")
output_lable = sg.Text("", key = "output")


window = sg.Window('Converter', layout = [[lable1, input1], [lable2, input2], [button1, output_lable]], font = ("Helvetica", 20 ))


while True:
    event, values = window.read()
    feet = float(values["feet"])
    inches = float(values["inches"])
    meters = converter_functions.convert_meters(feet, inches)
    window["Output"].update(value = f"{meters} m", text_color = "green")

window.close()