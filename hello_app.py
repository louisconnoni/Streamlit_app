# hello_app.py
# ------------------------------
# A simple Streamlit app that takes a name as input 
# and displays a greeting.
# ------------------------------

# 1. Import the Streamlit library
import streamlit as st

# 2. Add a title for your app
st.title("Hello App 👋")

# 3. Create a text input box where the user can type their name
name = st.text_input("Enter your name:")

# 4. Add a button to submit the request
if st.button("Say Hello"):
    # 5. When the button is clicked, show the greeting
    st.write(f"Hello, {name}!")

    # If no name is entered, we can handle that too
    if name.strip() == "":
        st.warning("Please enter a name above before clicking the button.")
