import streamlit as st
from chatbot import basic_chatbot_response
import json

st.set_page_config(
    page_title="Healthcare AI Assistant",
    page_icon="🏥",
    layout="wide"
)

st.sidebar.title("🏥 Healthcare Assistant")
st.sidebar.info(
"""
AI-powered symptom checker.

✅ Multiple symptom detection  
✅ Confidence estimation  
✅ Educational purpose only
"""
)

with open("symptoms_data.json") as f:
    symptoms_data = json.load(f)

symptom_list = list(symptoms_data.keys())

selected_symptom = st.sidebar.selectbox(
    "Choose a symptom (optional)",
    ["None"] + symptom_list
)

st.title("🩺 AI Healthcare Chatbot")
st.caption("Describe your symptoms naturally")

st.divider()

if "messages" not in st.session_state:
    st.session_state.messages = []


for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

user_input = st.chat_input("Example: I have sore throat and back pain")

if user_input or selected_symptom != "None":

    if selected_symptom != "None":
        user_input = selected_symptom

    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.write(user_input)

    response = basic_chatbot_response(user_input)

    st.session_state.messages.append(
        {"role": "assistant", "content": response}
    )

    with st.chat_message("assistant"):
        st.write(response)

st.divider()
st.caption("⚠️ Educational use only. Not a substitute for professional medical advice.")