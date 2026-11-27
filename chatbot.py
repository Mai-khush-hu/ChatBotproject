import streamlit as st
from groq import Groq

# ==================================================
# PUT YOUR GROQ API KEY HERE
# ==================================================

GROQ_API_KEY = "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"


# ==================================================
# CREATE GROQ CLIENT
# ==================================================

client = Groq(api_key=GROQ_API_KEY)


# ==================================================
# STREAMLIT PAGE SETTINGS
# ==================================================

st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖"
)

st.title("🤖 AI Chatbot")
st.caption("Powered by Groq")


# ==================================================
# CHAT HISTORY
# ==================================================

if "messages" not in st.session_state:
    st.session_state.messages = []


# ==================================================
# DISPLAY OLD MESSAGES
# ==================================================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# ==================================================
# USER INPUT
# ==================================================

user_input = st.chat_input("Ask me anything...")


# ==================================================
# SEND MESSAGE
# ==================================================

if user_input:

    # Display user message
    with st.chat_message("user"):
        st.markdown(user_input)

    # Save user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })


    # ==================================================
    # GROQ API REQUEST
    # ==================================================

    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            response = client.chat.completions.create(
                model="openai/gpt-oss-120b",
                messages=st.session_state.messages
            )

            ai_response = response.choices[0].message.content

            st.markdown(ai_response)


    # Save AI response
    st.session_state.messages.append({
        "role": "assistant",
        "content": ai_response
    })


# ==================================================
# CLEAR CHAT BUTTON
# ==================================================

if st.sidebar.button("🗑️ Clear Chat"):

    st.session_state.messages = []

    st.rerun()
