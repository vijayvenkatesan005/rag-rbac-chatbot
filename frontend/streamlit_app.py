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

    if st.button("Log out"):
        st.session_state.user = None
        st.session_state.messages = []
        st.rerun()

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    question = st.chat_input("Ask a question about company data...")

    if question:
        st.session_state.messages.append({"role": "user", "content": question})
        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                resp = requests.post(
                    f"{API_URL}/chat",
                    params={"message": question},
                    auth=(user["username"], user["password"]),
                )
                reply = resp.json()["answer"]
            st.markdown(reply)

        st.session_state.messages.append({"role": "assistant", "content": reply})

    
