import streamlit as st
import functions


st.title("My to-do app")
st.subheader("This will increase your productivity")

todos = functions.get_todos()

def new_todo():
    new_todo = st.session_state["input"] + "\n"
    todos.append(new_todo)
    functions.write_todos(todos)


for index,todo in enumerate(todos):
    checkbox = st.checkbox(todo, key=todo)
    if checkbox:
        todos.pop(index)
        functions.write_todos(todos)
        del st.session_state[todo]
        st.rerun()




st.text_input(label = "", placeholder = "Enter a new todo", key = "input", on_change = new_todo )









