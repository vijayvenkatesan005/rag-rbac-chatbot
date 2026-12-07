import requests
import streamlit as st

API_URL = "http://127.0.0.1:8000"

st.title("FinSolve Internal Assistant")
st.write("Ask questions about company data, based on your role.")

if "user" not in st.session_state:
    st.session_state.user = None

if st.session_state.user is None:
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Log in"):
        resp = requests.get(f"{API_URL}/login", auth=(username, password))
        if resp.status_code == 200:
            st.session_state.user = {
                "username": username,
                "password": password,
                "role": resp.json()["role"],
            }
            st.rerun()
        else:
            st.error("Invalid username or password")

else:
    user = st.session_state.user
    st.success(f"Logged in as {user['username']} ({user['role']})")

