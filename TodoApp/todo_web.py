import streamlit as st
import functions1

todos = functions1.get_todos()

st.title("My ToDo Web App")
st.subheader("Testing sub header")
st.write("Testing normal text")

for todo in todos:
    st.checkbox(todo)

st.text_input("", placeholder="Add a new todo item..")