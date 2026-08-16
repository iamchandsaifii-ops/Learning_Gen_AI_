import streamlit as st
from dotenv import load_dotenv

from langchain_mistralai import ChatMistralAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage


# Load environment variables
load_dotenv()


# --------------------------------
# Page Configuration
# --------------------------------

st.set_page_config(
    page_title="Mistral AI Chatbot",
    page_icon="🤖",
    layout="centered"
)


# --------------------------------
# Custom CSS
# --------------------------------

st.markdown("""
<style>

    .main {
        background-color: #0e1117;
    }

    .title {
        text-align: center;
        font-size: 42px;
        font-weight: 700;
        margin-bottom: 5px;
    }

    .subtitle {
        text-align: center;
        color: #9ca3af;
        font-size: 16px;
        margin-bottom: 30px;
    }

    .style-box {
        padding: 20px;
        border-radius: 15px;
        background: #161b22;
        border: 1px solid #30363d;
        margin-bottom: 20px;
    }

    .selected-style {
        text-align: center;
        padding: 10px;
        border-radius: 10px;
        background: #1f2937;
        color: #ffffff;
        margin-bottom: 15px;
    }

    .stChatMessage {
        border-radius: 15px;
    }

</style>
""", unsafe_allow_html=True)


# --------------------------------
# Header
# --------------------------------

st.markdown(
    '<div class="title">🤖 Mistral AI Chatbot</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Choose your AI personality and start chatting</div>',
    unsafe_allow_html=True
)


# --------------------------------
# Model
# --------------------------------

model = ChatMistralAI(
    model="mistral-small-2506",
    temperature=0.7
)


# --------------------------------
# Style Selection
# --------------------------------

st.markdown(
    '<div class="style-box">',
    unsafe_allow_html=True
)

st.subheader("🎭 Choose Your AI Style")

choice = st.radio(
    "Select a personality:",
    options=["1", "2", "3"],
    format_func=lambda x: {
        "1": "🔥 Flexseed Style",
        "2": "😂 Funny Style",
        "3": "😡 Angry Style"
    }[x],
    horizontal=True
)

if choice == "1":
    mode = "You are a flexseed AI agent and reply in a flexseed style!"
    style_name = "🔥 Flexseed Style"

elif choice == "2":
    mode = "You are a funny AI agent!"
    style_name = "😂 Funny Style"

elif choice == "3":
    mode = "You are an angry AI agent!"
    style_name = "😡 Angry Style"


st.markdown(
    f'<div class="selected-style">Selected: <b>{style_name}</b></div>',
    unsafe_allow_html=True
)

st.markdown("</div>", unsafe_allow_html=True)


# --------------------------------
# Initialize Messages
# --------------------------------

if "messages" not in st.session_state:

    st.session_state.messages = [
        SystemMessage(content=mode)
    ]


# --------------------------------
# Display Chat History
# --------------------------------

for message in st.session_state.messages:

    if isinstance(message, HumanMessage):

        with st.chat_message("user"):
            st.write(message.content)

    elif isinstance(message, AIMessage):

        with st.chat_message("assistant"):
            st.write(message.content)


# --------------------------------
# Chat Input
# --------------------------------

prompt = st.chat_input("Type your message...")


if prompt:

    # Stop conversation
    if prompt == "0":

        st.info("🛑 Conversation stopped.")

    else:

        # Add Human Message
        human_message = HumanMessage(content=prompt)

        st.session_state.messages.append(
            human_message
        )

        # Display User Message
        with st.chat_message("user"):
            st.write(prompt)

        # Get AI Response
        with st.chat_message("assistant"):

            with st.spinner("Mistral is thinking..."):

                response = model.invoke(
                    st.session_state.messages
                )

            st.write(response.content)

        # Add AI Message
        st.session_state.messages.append(
            AIMessage(content=response.content)
        )


        