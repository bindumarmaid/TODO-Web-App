import FreeSimpleGUI as sg
from files.App1 import functions
import time


clock = sg.Text(time.strftime("%H:%M:%S"))
lable1 = sg.Text("Type a todo")
input1 = sg.InputText(tooltip="Enter the todo", key="todo")
add_button = sg.Button("Add")
list_box = sg.Listbox(values=functions.get_todos(), key="todos",
                      enable_events=True, size=[40, 10])
edit_button = sg.Button("Edit")
complete_button = sg.Button("Complete")
exit_button = sg.Button("Exit")

window = sg.Window('My Todo App', layout =
                    [[clock],
                    [lable1],
                    [input1, add_button],
                    [list_box, edit_button, complete_button],
                    [exit_button]],
                   font=("Helvetica", 20))
while True:

    event, values = window.read()
    print(event)
    print(values)

    match event:
        case "Add":
            todos = functions.get_todos()
            new_todo = values["todo"]
            todos.append(new_todo + '\n')
            functions.write_todos(todos)

            window["todos"].update(values=todos)

        case "Edit":
            todo_to_edit = values["todos"][0]
            new_todo = values["todo"]
            todos = functions.get_todos()
            index = todos.index(todo_to_edit)
            todos[index] = new_todo + '\n'
            functions.write_todos(todos)

            window["todos"].update(values=todos)

        case "todos":
            window["todo"].update(value=values["todos"][0])

        case "Complete":
            todo_to_complete = values["todos"][0]
            todos = functions.get_todos()
            todos.remove(todo_to_complete)
            functions.write_todos(todos)

            window["todos"].update(values=todos)

        case "Exit":
            break

        case sg.WINDOW_CLOSED:
            break

window.close()
