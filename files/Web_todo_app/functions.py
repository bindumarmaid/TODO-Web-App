FILE_PATH = "/Users/bindg/PycharmProjects/Myproject/files/Web_todo_app/todos.txt"

def get_todos(file_path = FILE_PATH):
    """ Read  a text file and return the
    list of todos
    """
    with open(file_path, "r") as file_local:
        todos_loacl = file_local.readlines()
        return todos_loacl

def write_todos(todos_arg, file_path = FILE_PATH,):
    """ write the todo item in text file """
    with open(file_path, "w") as file:
        file.writelines(todos_arg)

if __name__ == "__main__":
    print(get_todos())