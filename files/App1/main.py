import functions
#from functions import get_todos, write_todos
while True:
    user_input = input("Select your choice: add, show, edit, complete,exit: ")
    user_input = user_input.strip().lower()
    if user_input.startswith("add"):
        todo = user_input[4:]

        todos = functions.get_todos()

        todos.append(todo + '\n' )

        functions.write_todos(todos)

    elif user_input.startswith("show"):

        todos = functions.get_todos()

        for index,item in enumerate(todos):
            item = item.strip('\n')
            row = f"{index + 1} - {item}"
            print(row)

    elif user_input.startswith("edit"):
        try:
            number = int(user_input[4:])
            number = number - 1
            new_todo = input("Enter new todo")
            todos = functions.get_todos()
            todos[number] = new_todo
            functions.write_todos(todos)
        except ValueError:
            print("Enter valid command")

    elif user_input.startswith("complete"):
        try:
            number = int(user_input[9:])
            todos = functions.get_todos()
            index = number - 1
            todos_to_remove = todos[index].strip('\n')
            todos.pop(index)
            functions.write_todos(todos)
            message = f"{todos_to_remove} has been removed from the list"
            print(message)
        except IndexError:
            print("Enter valid command")

    elif user_input.startswith("exit"):
        break


print("Bye!!!")






