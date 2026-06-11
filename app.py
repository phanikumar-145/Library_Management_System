import streamlit as st
import requests
import pandas as pd

API_URL = "http://127.0.0.1:8000"

st.title("📚 Library Management System")

menu = st.sidebar.selectbox(
    "Menu",
    ["Add Book", "View Books", "Update Book", "Delete Book"]
)

# ADD BOOK
if menu == "Add Book":

    st.header("Add Book")

    title = st.text_input("Title")
    author = st.text_input("Author")
    genre = st.text_input("Genre")
    year = st.number_input("Published Year", step=1)

    if st.button("Add"):

        payload = {
            "title": title,
            "author": author,
            "genre": genre,
            "published_year": int(year)
        }

        response = requests.post(f"{API_URL}/books", json=payload)

        if response.status_code == 200:
            st.success("Book Added Successfully")


# VIEW BOOKS
elif menu == "View Books":

    st.header("All Books")

    response = requests.get(f"{API_URL}/books")

    if response.status_code == 200:
        data = response.json()

        if data:
            st.dataframe(pd.DataFrame(data))
        else:
            st.info("No Books Available")


# UPDATE BOOK
elif menu == "Update Book":

    st.header("Update Book")

    book_id = st.number_input("Book ID", step=1)

    title = st.text_input("New Title")
    author = st.text_input("New Author")
    genre = st.text_input("New Genre")
    year = st.number_input("New Published Year", step=1)

    if st.button("Update"):

        payload = {
            "title": title,
            "author": author,
            "genre": genre,
            "published_year": int(year)
        }

        response = requests.put(
            f"{API_URL}/books/{book_id}",
            json=payload
        )

        if response.status_code == 200:
            st.success("Book Updated")


# DELETE BOOK
elif menu == "Delete Book":

    st.header("Delete Book")

    book_id = st.number_input("Book ID", step=1)

    if st.button("Delete"):

        response = requests.delete(
            f"{API_URL}/books/{book_id}"
        )

        if response.status_code == 200:
            st.success("Book Deleted")