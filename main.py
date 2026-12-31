import os
from dotenv import load_dotenv
from groq import Groq
import streamlit as st

load_dotenv()

MODEL = "openai/gpt-oss-20b"
SYSTEM = {"role": "system", "content": "You are a friendly, concise assistant."}
MAX_HISTORY = 20

st.set_page_config(page_title="Genlab Chat", page_icon="💬")
st.title("Genlab Groq Chat")

def get_api_key():
    # Local runs read .env; Streamlit Cloud reads the app's Secrets.
    try:
        return st.secrets["GROQ_API_KEY"]
    except Exception:
        return os.getenv("GROQ_API_KEY")

api_key = get_api_key()
if not api_key:
    st.error("GROQ_API_KEY not found in .env")
    st.stop()

client = Groq(api_key=api_key)

if "messages" not in st.session_state:
    st.session_state.messages = [SYSTEM]

with st.sidebar:
    st.caption(f"Model: `{MODEL}`")
    if st.button("Clear chat", use_container_width=True):
        st.session_state.messages = [SYSTEM]
        st.rerun()

for msg in st.session_state.messages:
    if msg["role"] == "system":
        continue
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

prompt = st.chat_input("Message...")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    try:
        stream = client.chat.completions.create(
            model=MODEL,
            messages=st.session_state.messages,
            stream=True,
        )

        with st.chat_message("assistant"):
            placeholder = st.empty()
            reply_parts = []
            for chunk in stream:
                delta = chunk.choices[0].delta.content or ""
                reply_parts.append(delta)
                placeholder.markdown("".join(reply_parts))

        reply = "".join(reply_parts)
        st.session_state.messages.append({"role": "assistant", "content": reply})

        if len(st.session_state.messages) > 1 + MAX_HISTORY:
            st.session_state.messages = [SYSTEM] + st.session_state.messages[-MAX_HISTORY:]

    except Exception as e:
        st.session_state.messages.pop()
        st.error(f"Error: {e}")
